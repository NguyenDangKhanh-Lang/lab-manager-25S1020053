
# TINH NANG 2: XEM THIET BI DANG MUON
def xem_dang_muon():

    dem = 0

    print("DANH SACH THIET BI DANG MUON")

    for ma_tb, thong_tin in thiet_bi.items():

        if thong_tin["ma_sv"] is not None:

            print("Ma thiet bi:", ma_tb)
            print("Ten thiet bi:", thong_tin["ten"])
            print("Ma sinh vien:", thong_tin["ma_sv"])
            print("So ngay muon:", thong_tin["so_ngay_muon"])

            print("----------------------")

            dem += 1

    return dem
