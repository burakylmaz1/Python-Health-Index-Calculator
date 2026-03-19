boy=float(input("boyunuz:"))
kılo=int(input("kilonuz:"))

hesap=(kılo/(boy**2))


if(hesap<18.5):
    print("zayıfsınız kilo almanız lazım!!!")

elif(hesap>=18.5 and hesap<=25):
    print("boy kilo endeksiniz normal tebrikler!!!")

elif(hesap>=25 and hesap<=30):
    print("fazla kilolusunuz zayıflamınız lazım!!!")

elif(hesap>=30):
    print("Obezite tehlikesi olabilir!!!")



