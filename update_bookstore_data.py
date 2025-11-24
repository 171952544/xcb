import json
import re

# 读取JSON文件数据
def read_json_data():
    with open('农家书屋数据.json', 'r', encoding='utf-8') as f:
        return json.load(f)

# 创建一个更简单的脚本来更新HTML文件
def update_html_file():
    # 读取JSON数据
    json_data = read_json_data()
    print(f'已读取JSON数据，共{len(json_data)}条记录')
    
    # 创建序号到name和description的映射
    data_map = {}
    for item in json_data:
        seq = item['序号']
        data_map[seq] = {
            'name': item['name'],
            'description': item['description']
        }
    
    # 读取HTML文件的每一行
    with open('湘潭市农家书屋一栏图.html', 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # 标志位
    in_markers_array = False
    marker_index = 0
    updated_count = 0
    output_lines = []
    
    # 简化查找逻辑，直接在整个文件中查找包含markers和A类书屋的部分
    content = ''.join(lines)
    
    # 尝试找到A类书屋的markers数组位置
    start_pattern = '"A类书屋":\s*{[^}]*"markers":\s*\['
    start_match = re.search(start_pattern, content, re.DOTALL)
    
    if not start_match:
        print('未找到A类书屋的markers数组起始位置')
        return False
    
    start_pos = start_match.end()
    
    # 找到对应的结束括号
    end_pos = -1
    bracket_count = 1
    for i in range(start_pos, len(content)):
        if content[i] == '[':
            bracket_count += 1
        elif content[i] == ']':
            bracket_count -= 1
            if bracket_count == 0:
                end_pos = i
                break
    
    if end_pos == -1:
        print('未找到A类书屋的markers数组结束位置')
        return False
    
    # 提取markers数组内容
    markers_content = content[start_pos:end_pos]
    
    # 简单地将所有155条记录的name和description替换进去
    # 我们将创建一个新的markers数组
    new_markers = []
    
    # 首先提取现有的每个marker对象，保留其坐标等其他属性
    marker_objects = re.findall(r'\{[^}]*\}', markers_content)
    print(f'已找到{len(marker_objects)}个marker对象')
    
    # 确保有155个marker对象
    if len(marker_objects) != 155:
        print(f'警告：找到的marker对象数量({len(marker_objects)})与预期的155个不符')
    
    # 更新每个marker对象
    for i, marker_obj in enumerate(marker_objects):
        if i < 155 and (i + 1) in data_map:
            # 替换name
            name_pattern = r'"name"\s*:\s*"[^"]*"'
            new_name = f'"name": "{data_map[i+1]["name"]}"'
            marker_obj = re.sub(name_pattern, new_name, marker_obj)
            
            # 替换description
            desc_pattern = r'"description"\s*:\s*"[^"]*"'
            new_desc = f'"description": "{data_map[i+1]["description"]}"'
            marker_obj = re.sub(desc_pattern, new_desc, marker_obj)
            updated_count += 1
        new_markers.append(marker_obj)
    
    # 构建新的markers数组字符串
    new_markers_str = ',\n        '.join(new_markers)
    
    # 替换原内容中的markers数组
    updated_content = content[:start_pos] + new_markers_str + content[end_pos:]
    
    # 写回HTML文件
    with open('湘潭市农家书屋一栏图.html', 'w', encoding='utf-8') as f:
        f.write(updated_content)
    
    print(f'更新完成！共更新了{updated_count}条记录')
    return True

if __name__ == '__main__':
    update_html_file()