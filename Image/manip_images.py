#IMPORTS

from PIL import Image

#FONCTIONS

def lire_image(image):
    i=Image.open(image)
    for y in range(i.size[1]):
        for x in range(i.size[0]):
            c=i.getpixel((x,y))
            print(c)
    print("")

def copie_image(image):
    i=Image.open(image)
    sortie=i.copy()
    sortie.save("Imageout.bmp")

def transpose(image,nom="Transpose.bmp"):
    """Crée la transposée de l'image

    Args:
        image (str): le nom du fichier image d'entrée
        nom (str, optional): le nom du fichier image de sortie
    """    
    i=Image.open(image)
    sortie=Image.new(i.mode,(i.size[1],i.size[0]))
    for y in range(i.size[1]):
        for x in range(i.size[0]):
            sortie.putpixel((y,x),i.getpixel((x,y)))
    sortie.save(nom)

def miroir(image,nom):
    """crée l'image miroir de l'image d'entrée

    Args:
        image (str): le nom de l'image d'entrée
        nom (str): le nom de l'image de sortie
    """    
    i=Image.open(image)
    sortie=Image.new(i.mode,i.size)
    for y in range(i.size[1]):
        for x in range(i.size[0]):
            sortie.putpixel((i.size[0]-x-1,y),i.getpixel((x,y)))
    sortie.save(nom)

def niveau_de_gris(image,nom):
    i=Image.open(image)
    sortie=Image.new(i.mode,i.size)
    for y in range(i.size[1]):
        for x in range(i.size[0]):
            r,v,b=i.getpixel((x,y))
            gris=(r+v+b)//3
            sortie.putpixel((x,y),(gris,gris,gris))
    sortie.save(nom)

def noir_et_blanc(image,nom):
    i=Image.open(image)
    sortie=Image.new(i.mode,i.size)
    for y in range(i.size[1]):
        for x in range(i.size[0]):
            r,v,b=i.getpixel((x,y))
            if (r*r+v*v+b*b)>255*255*3//2:
                sortie.putpixel((x,y),(255,255,255))
            else:
                sortie.putpixel((x,y),(0,0,0))
    sortie.save(nom)

#SCRIPT

#lire_image("Image3.bmp")
#transpose("Imagetest.bmp","Imageout0.bmp")
#miroir("hall-mod_0.bmp","Imageout1.bmp")
#niveau_de_gris("ImageExemple.bmp","Imageout2.bmp")
noir_et_blanc("ImageExemple.bmp","Imageout3.bmp")