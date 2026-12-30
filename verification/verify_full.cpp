// Standalone C++20 direct full-graph acyclic vertex coloring verifier.
// Reads exactly 2^d unsigned color bytes from stdin (one byte per vertex of Q_d).
// Verifies:
//   1. Exact vertex count V = 2^d (no truncation, no trailing bytes)
//   2. Valid color palette {0, ..., k - 1} with all k classes nonempty
//   3. Zero monochromatic edges across all d * 2^(d - 1) undirected edges
//   4. Zero bichromatic cycles across all C(k, 2) unordered color pairs via DSU
//
// Usage: verify_full <d> <k> < raw_coloring.bin
#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <vector>

using namespace std;

int main(int argc, char **argv) {
    if (argc != 3) {
        cerr << "Usage: verify_full <d> <k>\n";
        return 2;
    }
    int d = atoi(argv[1]);
    int k = atoi(argv[2]);
    if (d < 1 || d > 25 || k < 2 || k > 16) {
        cerr << "REJECT invalid parameters d=" << d << " k=" << k << "\n";
        return 2;
    }

    const int n = 1 << d;
    vector<unsigned char> C(n);
    if (!cin.read(reinterpret_cast<char *>(C.data()), n) || cin.get() != EOF) {
        cerr << "REJECT input length mismatch (expected " << n << " bytes)\n";
        return 3;
    }

    vector<int> class_size(k, 0);
    for (unsigned char c : C) {
        if (c >= k) {
            cerr << "REJECT color out of range: " << int(c) << " >= " << k << "\n";
            return 4;
        }
        class_size[c]++;
    }
    for (int a = 0; a < k; a++) {
        if (class_size[a] == 0) {
            cerr << "REJECT empty color class " << a << "\n";
            return 5;
        }
    }

    // Pass 1: verify properness across every undirected edge of Q_d before cycle checks.
    for (int v = 0; v < n; v++) {
        unsigned char cv = C[v];
        for (int bit = 1; bit < n; bit <<= 1) {
            if ((v & bit) == 0 && C[v ^ bit] == cv) {
                cerr << "REJECT monochromatic edge (" << v << ", " << (v ^ bit)
                     << ") color=" << int(cv) << "\n";
                return 6;
            }
        }
    }

    // Pass 2: verify every unordered color pair induces a forest via DSU.
    long long total_edges = 0;
    for (int a = 0; a < k; a++) {
        // For low color a, allocate one DSU node per (vertex v of color a, partner color b > a),
        // while high-color vertices w (color b > a) each need only one DSU node in this pass.
        const int partners = k - a - 1;
        vector<int> parent(static_cast<size_t>(n) + static_cast<size_t>(partners) * class_size[a], -1);

        auto find_root = [&](int v) {
            while (parent[v] >= 0) {
                if (parent[parent[v]] >= 0) {
                    parent[v] = parent[parent[v]];
                }
                v = parent[v];
            }
            return v;
        };

        int idx = 0;
        for (int v = 0; v < n; v++) {
            if (C[v] != a) continue;
            for (int bit = 1; bit < n; bit <<= 1) {
                int w = v ^ bit;
                int b = C[w];
                if (a == b) {
                    cerr << "REJECT monochromatic edge (" << v << ", " << w << ") color=" << a << "\n";
                    return 6;
                }
                if (b < a) continue;
                int left = find_root(n + idx * partners + (b - a - 1));
                int right = find_root(w);
                if (left == right) {
                    cerr << "REJECT bichromatic cycle in color pair (" << a << ", " << b << ")\n";
                    return 7;
                }
                if (parent[left] > parent[right]) swap(left, right);
                parent[left] += parent[right];
                parent[right] = left;
                total_edges++;
            }
            idx++;
        }
    }

    const long long expected_edges = 1LL * d * n / 2;
    if (total_edges != expected_edges) {
        cerr << "REJECT edge count mismatch: got " << total_edges
             << " expected " << expected_edges << "\n";
        return 8;
    }

    cout << "PASS direct Q" << d
         << " k=" << k
         << " V=" << n
         << " E=" << total_edges
         << " pairs=" << (k * (k - 1) / 2)
         << " mono=0 cyclic=0\n";
    return 0;
}
