
# TINH NANG 3: TRA THIET BI
def tra_thiet_bi(ma_tb, so_ngay_giu):

    if ma_tb not in thiet_bi:
        return -1

    if thiet_bi[ma_tb]["ma_sv"] is None:
        return -1

    if so_ngay_giu < 0:
        return -1

    so_ngay_muon = thiet_bi[ma_tb]["so_ngay_muon"]

    so_ngay_tre = max(0, so_ngay_giu - so_ngay_muon)

    tien_phat = so_ngay_tre * MUC_PHAT

    # Cap nhat trang thai sau khi tra
    thiet_bi[ma_tb]["ma_sv"] = None
    thiet_bi[ma_tb]["so_ngay_muon"] = 0

    return tien_phat
