# Quy Hoạch động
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

    return dp


# Truy vết
def truy_vet(dp, chi_phi, ngan_sach):
    n = len(chi_phi)
    w = ngan_sach
    chon = []

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            chon.append(i)
            w -= chi_phi[i-1]

    chon.reverse()
    return chon


# Đọc FIle
f = open("input.txt", "r")

n, ngan_sach = map(int, f.readline().split())

chi_phi = []
loi_nhuan = []

for i in range(n):
    c, l = map(int, f.readline().split())
    chi_phi.append(c)
    loi_nhuan.append(l)

f.close()


dp = knapsack(chi_phi, loi_nhuan, ngan_sach)
ket_qua = dp[n][ngan_sach]

chon = truy_vet(dp, chi_phi, ngan_sach)


# GHi FIle
f = open("output.txt", "w")
f.write("Loi nhuan toi da: " + str(ket_qua) + "\n")
f.write("Chon quang cao: " + " ".join(map(str, chon)))
f.close()