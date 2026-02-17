import cv2
resim=cv2.imread("yalic_apkini.jpg")
video=cv2.VideoCapture(1)
cv2.line(resim,(100,200),(500,200),(200,100,61),3)
cv2.line(resim,(100,200),(300,100),(200,100,61),3)
cv2.line(resim,(500,200),(300,100),(200,100,61),3)
cv2.rectangle(resim,(200,200),(450,500),(200,100,61),3)
cv2.circle(resim,(532,351),100,(200,100,61),3)
cv2.putText(resim,"poyraz",(210,175),6,2,(200,100,61),2)
cv2.imshow("yalic_apkini",resim)

cv2.waitKey(0)
cv2.destroyAllWindows()
