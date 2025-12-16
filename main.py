import pydicom as pd
import numpy as np
import matplotlib.pyplot as plt

#single 2D dicom file path
path = r"C:\Users\swara\Downloads\CT_Denoising_project\201.000000-PANCREAS DI iDose 3-97846.CT\1-047.dcm"

file = pd.dcmread(path)

#converting the dicom file into a pixel array
img = file.pixel_array

#converting the pixel values to float for normalization
img_float = img.astype(float)

#normalization of pixel values between 0 and 1
norm = (img_float -img_float.min())/(img_float.max()-img_float.min())

#extracting mean, min, max and std of the pixel values
details = np.mean(norm),np.min(norm),np.max(norm),np.std(norm)

#creating a mask of pixel values having value more than the normalized mean value
mask = norm >= np.mean(norm)
plt.imshow(mask,cmap='gray')
plt.title('Threshold Based Mask')
plt.show()
