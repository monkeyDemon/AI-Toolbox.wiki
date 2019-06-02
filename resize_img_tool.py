# -*- coding: utf-8 -*-
"""
Created on Sun Jun  2 20:56:49 2019

@author: zyb_as
"""
import os
import cv2

src_dir = 'temp'
file_name_list = []
for file_name in os.listdir(src_dir):
    file_name_list.append(file_name)

for file_name in file_name_list:
    src_path = os.path.join(src_dir, file_name)
    dst_path = os.path.join(src_dir, 'resize_' + file_name)
    img = cv2.imread(src_path)
    img = cv2.resize(img, (500,500))
    cv2.imwrite(dst_path, img)