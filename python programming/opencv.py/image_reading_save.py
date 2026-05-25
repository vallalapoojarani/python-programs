import cv2
#img1=cv2.imread(r"c:\Users\POOJA\Downloads\ganesha.jpg",1)
#img1=cv2.resize(img1,(1000,800))
#cv2.imshow("colored image",img1)
#print("give image with color==\n",img1)
#cv2.waitKey(0)
#cv2.destroyAllWindows()

##cv2.imread_grayscale or use 0 for black and white
#img1=cv2.imread(r"c:\Users\POOJA\Downloads\ganesha.jpg",0)
#img1=cv2.resize(img1,(1000,800))
#cv2.imshow("gray scale",img1)
#print("give image with grayscale==\n",img1)
#cv2.waitKey(0)

##cv2.imread_unchanged loads image as such inluding alpha
#img1=cv2.imread(r"c:\Users\POOJA\Downloads\ganesha.jpg",-1)
#img1=cv2.resize(img1,(1000,800))
#cv2.imshow("original image",img1)
#print("image in original==\n",img1)
#cv2.waitKey(0)
  
#image coverting image into gray
img1=cv2.imread(r"c:\Users\POOJA\Downloads\ganesha.jpg",0)
img1=cv2.resize(img1,(560,800))
img1=cv2.flip(img1,-1)#rotating the with it have 3 parameters like 1,-1,0
cv2.imshow("gray scale",img1)
word =cv2.waitKey(0)& 0xFF
if word == ord("q"):
    cv2.destroyAllWindows()
elif word == ord("s"):
    cv2.imwrite("output.png",img1)# if it accepts this it will save the image in the file path
    cv2.destroyAllWindows()
