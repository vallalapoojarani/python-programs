import numpy as np
import cv2
img=cv2.imread(r"c:\Users\POOJA\Downloads\ganesha.jpg")
img=cv2.resize(img,(600,700))

## if we want black background we use zeros or for white we use ones
img=np.zeros([512,512,3],np.uint8)*255
img=np.ones([512,512,3],np.uint8)*255

## shapes(starting,ending,color,thicknes)
img=cv2.line(img,(0,0),(200,200),(154,92,428),8)
img=cv2.arrowedLine(img,(0,125),(255,255),(255,0,125),10)
img=cv2.rectangle(img,(384,10),(510,128),(128,0,255),8)
img=cv2.cricle(img,(447,125),63,(213,255,0)-5)
img=cv2.ellipse(img,(400,600),(100,50),0,180,155,5)
pts=np.array([[100,150],[200,300],[170,20],[50,10]],np.int32)
pts=pts.reshape((-1,1,2))
img=cv2.polylines(img,[pts],True,(0,255,155))

##font text
font=cv2.FONT_ITALIC
img=cv2.putText(img,'THOR',(20,500),font,4,(0,125,255))

cv2.imshow("image",img)
cv2.waitKey(0)
cv2.destroyAllWindows()