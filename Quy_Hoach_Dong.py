def knapsack(chi_phi, loi_nhuan, ngan_sach):
    n = len(chi_phi)
    dp = [[0]*(ngan_sach+1) for _ in range(n+1)]

    for i in range(1, n+1):
        for w in range(ngan_sach+1):
            if chi_phi[i-1] <= w:
                dp[i][w] = max(
                    dp[i-1][w],
                    dp[i-1][w - chi_phi[i-1]] + loi_nhuan[i-1]
                )
            else:
                dp[i][w] = dp[i-1][w]

    return dp[n][ngan_sach]


# ===== Đọc file input =====
with open("input.txt", "r") as f:
    n, ngan_sach = map(int, f.readline().split())
    
    chi_phi = []
    loi_nhuan = []
    
    for _ in range(n):
        c, l = map(int, f.readline().split())
        chi_phi.append(c)
        loi_nhuan.append(l)

# ===== Xử lý =====
ket_qua = knapsack(chi_phi, loi_nhuan, ngan_sach)

# ===== Ghi file output =====
with open("output.txt", "w") as f:
    f.write(str(ket_qua))