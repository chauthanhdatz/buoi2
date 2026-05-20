# 12.	Viết chương trình tính tổng S = 1+2+3+…+n, với n>=0.
# n = int(input("nhap so n:"))
# while n <0:
#     n = int(input("nhap so n:"))
# def Bai12():
#     s12=0
#     i=1
#     while i<=n:
#         s12=s12+i
#         i=i+1 
#     print("s= ",s12)
# *********************************************************
# *********************************************************
# 13.	Viết chương trình tính S(n) = 1 + 3 + 5 + … +(2n+1), với n>=0
# n = int(input("nhap so n:"))
# while n <0:
#     n = int(input("nhap so n:"))
# def Bai13():
#     s13=0
#     i=1
#     dem=0
#     while dem<=n:
#         s13=s13+i
#         i=i+2
#         dem=dem+1
#     print("s= ",s13)

# *********************************************************
# *********************************************************
# 14.	Viết chương trình tính S(n)= 1 + 1.2 + 1.2.3 + … + 1.2.3…n, với n>=0
# n = int(input("nhap so n:"))
# while n <0:
#     n = int(input("nhap so n:"))
# def Bai14():
#     s14=0
#     i=1
#     tich =1 
#     while i<=n:
#         tich=tich*i
#         s14=s14+tich
#         i=i+1
#     print("s=",s14)
# *********************************************************
# *********************************************************
# Bai12()
# Bai13()
# Bai14()
# *********************************************************
# *********************************************************
# def TamGiac ():
#     print("*")
#     print("**")
#     print("***")
#     print("****")

# TamGiac()

# def InPython(n):
#     for i in range(n):
#         print("python")
# n=6

# InPython(n)

# def TongAB(a,b):
#     c=a+b
#     return c
# a= 4;b=6
# print("tong =",TongAB(a,b) )
# print("tong =",TongAB(10,20) )
# *********************************************************
# *********************************************************
# *********************************************************
# 1.	Viết chương trình nhập vào số nguyên dương x. Kiểm tra xem x có phải là số nguyên tố không? 
# Số nguyên tố là số tự nhiên chỉ chia hết cho 1 và chính nó hay số nguyên tố là số chỉ có hai ước số. 
# n = int(input("nhap so n:"))
# while n <0:
#     n = int(input("nhap so n:"))
# def KiemTraSoNT(n):
#     if n < 2:
#         return False

#     for i in range(2, n):
#         if n % i == 0:
#             return False

#     return True
# if KiemTraSoNT(n):
#     print("chuan so nguyen to")
# else:
#     print("ko phai so nt")
# *********************************************************
# *********************************************************
# 2.2.Viết chương trình nhập vào số nguyên dương x. Kiểm tra xem x có phải là số hoàn thiện không? 
# Một số hoàn thiện là một số có tổng các ước số của nó (không kể nó) bằng chính nó. 
# n = int(input("nhap so n:"))
# while n <0:
#     n = int(input("nhap so n:"))
# def KiemTraSoHoanThien(n):
#     tong = 0

#     for i in range(1, n):
#         if n % i == 0:
#             tong += i

#     return tong == n
# if KiemTraSoHoanThien(n):
#     print("La so hoan thien")
# else:
#     print("Khong phai so hoan thien")
# *********************************************************
# *********************************************************
# 3.	Viết chương trình nhập vào số nguyên dương x. Kiểm tra xem x có phải là số chính phương không? 
# n = int(input("nhap so n:"))
# while n <0:
#     n = int(input("nhap so n:"))
# def KiemTraSoCP(n):
#     for i in range(n + 1):
#         if i * i == n:
#             return True
#     return False
# if KiemTraSoCP(n):
#     print("chuan so chinh phuong")
# else:
#     print("Khong phai so chinh phuong")
# *********************************************************
# *********************************************************
