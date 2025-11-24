import pandas as pd
import json
import os

# 设置文件路径
excel_file = r"c:\Users\陈成\Desktop\宣传部项目\副本（11.17修改稿）155农家书屋做优做强基本情况.xlsx"
json_file = r"c:\Users\陈成\Desktop\宣传部项目\农家书屋数据.json"

def excel_to_json(excel_path, json_path):
    try:
        # 读取Excel文件
        print(f"正在读取Excel文件: {excel_path}")
        df = pd.read_excel(excel_path)
        
        # 打印前几行数据和列名，用于调试
        print("\nExcel文件的列名:")
        print(df.columns.tolist())
        
        print("\n前5行数据:")
        print(df.head())
        
        # 将数据转换为JSON格式
        print("\n正在转换为JSON格式...")
        
        # 转换为字典列表
        data_dict = df.to_dict('records')
        
        # 保存为JSON文件，使用ensure_ascii=False来正确处理中文
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(data_dict, f, ensure_ascii=False, indent=2)
        
        print(f"\nJSON文件已成功保存到: {json_path}")
        print(f"共转换了 {len(data_dict)} 条记录")
        
        return True
        
    except Exception as e:
        print(f"转换过程中出现错误: {str(e)}")
        return False

if __name__ == "__main__":
    # 检查Excel文件是否存在
    if not os.path.exists(excel_file):
        print(f"错误: Excel文件 '{excel_file}' 不存在")
    else:
        # 执行转换
        excel_to_json(excel_file, json_file)