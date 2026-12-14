
# MUC PHAT
MUC_PHAT = 6000

# Danh sach thiet bi
thiet_bi = {
    "TB01": {
        "ten": "May tinh",
        "ma_sv": None,
        "so_ngay_muon": 0
    },
    "TB02": {
        "ten": "May chieu",
        "ma_sv": None,
        "so_ngay_muon": 0
    },
    "TB03": {
        "ten": "Ban phim",
        "ma_sv": None,
        "so_ngay_muon": 0
    }
}


# TINH NANG 1: MUON THIET BI
def muon_thiet_bi(ma_tb, ma_sv, so_ngay):

    if ma_tb not in thiet_bi:
        return False

    if thiet_bi[ma_tb]["ma_sv"] is not None:
        return False

    thiet_bi[ma_tb]["ma_sv"] = ma_sv
    thiet_bi[ma_tb]["so_ngay_muon"] = so_ngay

    return True
