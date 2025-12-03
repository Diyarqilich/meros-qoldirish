# #N1
# class Kompyuter :
#     def __init__(self,name,color):
#         self.name=name
#         self.color=color
#     def makbook(self):
#         return f'kampning ismi {self.name} va rangi {self.color}'
# hp=Kompyuter('Asus','black')
# print(hp.makbook())

# class Noutbuk(Kompyuter) :
#     def __init__(self, name, color,age):
#         super().__init__(name, color)
#         self.age=age
#     def makbook(self):
#         return  f'{super().makbook()} va yili {self.age}'
# boy=Noutbuk('hp','blue',12)
# print(boy.makbook())

# class Phone(Kompyuter) :
#     def __init__(self, name, color,protsestor):
#         super().__init__(name, color,)
#         self.protsestor=protsestor
#     def makbook(self):
#         return  f'{super().makbook()} va protsestori {self.protsestor}'
# boy=Noutbuk('iphone','blue',234)
# print(boy.makbook())
# # N2
# class Xodim :
#     def __init__(self,ismi,yosh):
#         self.ismi=ismi
#         self.yosh=yosh
#     def ish(self):
#         return f'hodimni {self.ismi} va yoshi {self.yosh}'
# rab=Xodim('fiyor',15)
# print(rab.ish())

# class Menejer(Xodim) :
#     def __init__(self, ismi, yosh,boyi):
#         super().__init__(ismi, yosh)
#         self.boyi=boyi
#     def ish(self):
#         return f'{super().ish()} va boyi {self.boyi}'
# ol=Menejer('alyosha',13,168)
# print(ol.ish())

# class Dastuschi(Xodim) :
#     def __init__(self, ismi, yosh,rang):
#         super().__init__(ismi, yosh)
#         self.rang=rang
#     def ish(self):
#         return f'{super().ish()} va boyi {self.rang}'
# op=Dastuschi('alyosha',12,'blue')
# print(op.ish())
# #N3
# class Transport :
#     def __init__(self,model,rang):
#         self.model=model
#         self.rang=rang
        
#     def ish(self):
#         return f'{self.model} transportning modeli va {self.rang} rangi'
# rab=Transport('vertolyot','qora')
# print(rab.ish())

# class Avtobus(Transport) :
#     def __init__(self, model,rang,mator):
#         super().__init__(model,rang)
#         self.mator=mator
#     def ish(self):
#         return f'{super().ish()} va matori {self.mator}'
# ol=Avtobus('avtobus','red',"grrrr")
# print(ol.ish())

# class Samalyot(Transport) :
#     def __init__(self,model,rang,formasi):
#         super().__init__(model,rang)
#         self.formasi=formasi
#     def ish(self):
#         return f'{super().ish()} va {self.formasi}'
# op=Samalyot('isstribitel','blue',"uchburchak")
# print(op.ish())
# #N4
# class Transport :
#     def __init__(self,model,rang):
#         self.model=model
#         self.rang=rang
        
#     def ish(self):
#         return f'{self.model} transportning modeli va {self.rang} rangi'
# rab=Transport('vertolyot','qora')
# print(rab.ish())

# class Avtobus(Transport) :
#     def __init__(self, model,rang,mator):
#         super().__init__(model,rang)
#         self.mator=mator
#     def ish(self):
#         return f'{super().ish()} va matori {self.mator}'
# ol=Avtobus('avtobus','red',"grrrr")
# print(ol.ish())
# #N5
# class Kompyuter :
#     def __init__(self,name,color):
#         self.name=name
#         self.color=color
#     def makbook(self):
#         return f'kampning ismi {self.name} va rangi {self.color}'
# hp=Kompyuter('Asus','black')
# print(hp.makbook())

# class Noutbuk(Kompyuter) :
#     def __init__(self, name, color,age):
#         super().__init__(name, color)
#         self.age=age
#     def makbook(self):
#         return  f'{super().makbook()} va yili {self.age}'
# boy=Noutbuk('hp','blue',12)
# print(boy.makbook())