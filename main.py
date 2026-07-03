# This is a sample Python script.

# Press ⌃R to execute it or replace it with your code.
# Press Double ⇧ to search everywhere for classes, files, tool windows, actions, and settings.


import os
import random
import openpyxl
import re

def read_txt_file(file_path):
    """
    读取文本文件并返回其内容。

    :param file_path: 文本文件的路径
    :return: 文件内容的字符串
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
        return content
    except FileNotFoundError:
        return "文件未找到。请检查文件路径是否正确。"
    except IOError:
        return "读取文件时发生错误。请确保文件可读且路径正确。"
path='./patient_select-分三层'
results_path='./deepseek-v3/patient_select_分3层-rwd2-chn-v3-re-eng'
save_path ='./gpt-3.5/result-无缺失-all-q3q2-分三层'
files=os.listdir(results_path)
sorted_files = sorted(files, key=lambda x: int(re.match(r'\d+', x).group()))
#random.shuffle(files)
label=0
#print(files)

wb = openpyxl.Workbook()
ws = wb.active
ws.append(['name', 'diagnosis','label'])
i= 0
for i in range(0, 121):
    file=sorted_files[i]
    target_file=os.path.join(results_path,file)
    content = read_txt_file(target_file)
    content = content.lower()
    # if "aortic dissection suspect" in content:   #aortic dissection suspect
    #       label=label+1
    #       ws.append([file,1,1])
    #       #print(file)
    # else:
    #       ws.append([file, 0, 1])
    if "no aortic dissection" in content:  # 无主动脉夹层
          label=label+1
          ws.append([file,0,1])
    else:
        ws.append([file, 1, 1])

label_neg=0
for i in range(121,174):
    file=sorted_files[i]
    target_file=os.path.join(results_path,file)
    content = read_txt_file(target_file)
    content = content.lower()

    if "no aortic dissection" in content:  # 疑似 无主动脉夹层
            label_neg=label_neg+1
            ws.append([file,0,0])
    else:
            ws.append([file, 1, 0])


print(label)
print(label_neg)
wb.save(results_path+'.xlsx')