import pandas as pd
import os
def read_xlsx_file(file_path):
    """
    读取一个 .xlsx 文件并返回数据。

    :param file_path: 文件的路径
    :return: 包含文件数据的 pandas DataFrame
    """
    try:
        # 读取 .xlsx 文件
        data = pd.read_excel(file_path,sheet_name='预测数据')
        return data
    except Exception as e:
        print(f"读取文件时发生错误: {e}")
        return None
def read_xlsx_file_1(file_path):
    """
    读取一个 .xlsx 文件并返回数据。

    :param file_path: 文件的路径
    :return: 包含文件数据的 pandas DataFrame
    """
    try:
        # 读取 .xlsx 文件
        data = pd.read_excel(file_path,sheet_name='阴性')
        return data
    except Exception as e:
        print(f"读取文件时发生错误: {e}")
        return None
def produce_txt(data,dict,save_path,number,dict_1):
    '''A 60-year-old presented to the Clinic for check up.
    The patient reported a history of high blood pressure.
    The patient has symptoms of pain.
    The patient reported with chest pain.
    The patient reported with backache.
    The patient reported with chest tightness.
    The patient reported with sweat.
    The patient reported with breath with difficulty.
    These above symptoms are sudden.
    The patient's systolic and diastolic blood pressure were  137，50 respectively.'''
    txt=''
    txt=txt+" A {}-year-old presented to the Clinic for check up. ".format(data["年龄"])
    #print(list(dict.keys())[0])
    for i in list(dict.keys()):
        txt=txt+dict[i][data[i]]
    txt=txt+"The patient's systolic and diastolic blood pressure were  {},{} respectively. ".format(data["收缩压"],data['舒张压'])
    # for i in ['D-D二聚体']:#,'红细胞计数', ',,'尿素''肌酐',,,' '红细胞计数','白细胞计数'
    #     if pd.isna(data[i]):
    #         pass
    #     else:
    #         txt=txt+"The patient's {} value is {}. ".format(dict_1[i],data[i])
    #txt=txt+"What is the most likely diagnosis for this patient? " \
     #       "Choose one of the following to answer this question: \"aortic dissection.\" or \"No aortic dissection.\" No need to answer redundant content."
    if not os.path.exists(save_path):
        os.makedirs(save_path)

    # 文件名
    file_name = str(number)+'.txt'

    # 完整的文件路径
    file_path = os.path.join(save_path, file_name)

    # 打开文件并写入字符串
    with open(file_path, 'w', encoding='utf-8') as file:
        file.write(txt)

    file.close()

    print(f"字符串已保存到文件: {file_path}")

# 示例用法
if __name__ == "__main__":
    number= 1
    file_path = "./external-data0603.xlsx"  # 替换为你的文件路径
    save_path = 'patient_select_external_第一层'
    data = read_xlsx_file(file_path)
    dict={'性别':{0:'The patient is a woman. ',1:'The patient is a man. '},
          '高血压史':{0:"The patient has no history of hypertension. ",1:"The patient reported a history of high blood pressure. "},
          "胸痛":{0:"The patient did not show chest pain. ",1:"The patient reported with chest pain. "},
          '大汗':{0:'The patient did not show excessive sweating. ',1:'The patient reported with sweat. '},
          '呼吸困难':{0:"The patient did not show any difficulty breathing. ",1:'The patient reported with breath with difficulty. '},
          '是否突发':{0:'The above symptoms are not sudden. ',1:'These above symptoms are sudden. '},
          }
    dict_1={
        '红细胞计数':"Red blood cell count",
        '白细胞计数':'White blood cell count',
        '尿素':"Urea",
        '肌酐':"Creatinine",
        'D-D二聚体':'D-D dimers'

    }
    #print(data.shape[0])  #获取行数
    column_to_check = ['高血压史','胸痛','大汗','呼吸困难','是否突发','收缩压','舒张压','性别',
                       ]  #'红细胞计数','白细胞计数','D-D二聚体'
    for i in range(0,data.shape[0]):#
        row_to_check=data.loc[i, column_to_check]
        if row_to_check.isnull().any():
            pass
        else:
            produce_txt(data.iloc[i],dict,save_path,number,dict_1)
            number=number+1
    print(number)
    # data_1=read_xlsx_file_1(file_path)
    # for i in range(0,data_1.shape[0]):
    #     row_to_check=data_1.loc[i, column_to_check]
    #     if row_to_check.isnull().any():
    #         pass
    #     else:
    #         produce_txt(data_1.iloc[i],dict,save_path,number,dict_1)
    #         number=number+1
    #produce_txt(data.iloc[0])
    #print(data.iloc[75].isnull().any())