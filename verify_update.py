import re

# 验证HTML文件是否成功更新
def verify_update():
    # 读取HTML文件
    with open('湘潭市农家书屋一栏图.html', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 检查是否包含几个特定的name和description
    sample_names = [
        '清溪村农家书屋（清溪镇中心书屋）',
        '长湖村农家书屋（乡村相见）',
        '花园村农家书屋(碧玉小家)'
    ]
    
    found_count = 0
    for name in sample_names:
        if name in content:
            print(f'✓ 已找到名称: {name}')
            found_count += 1
        else:
            print(f'✗ 未找到名称: {name}')
    
    if found_count == len(sample_names):
        print('验证成功！HTML文件中的数据已成功更新。')
        return True
    else:
        print('验证失败！部分数据未找到。')
        return False

if __name__ == '__main__':
    verify_update()