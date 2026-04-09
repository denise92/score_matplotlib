import matplotlib.pyplot as plt
import numpy as np

# 中文字體
font_family = 'Microsoft JhengHei'

# 讀取 score.txt
with open('./score.txt', 'r') as f:
    scores = [int(line.strip()) for line in f.readlines()]

# 分數區間
bins = [0, 60, 70, 80, 90, 101]
labels = ['0-59', '60-69', '70-79', '80-89', '90-100']
counts, _ = np.histogram(scores, bins=bins)

# 長條圖顏色
colors = ["red", "orange", "yellow", "green", "cyan"]

# 繪製長條圖
plt.figure(figsize=(6.7, 6))
plt.bar(labels, counts, color=colors, edgecolor='black', alpha=0.9, width=0.6, label='人數')
plt.xlabel('分數級距', fontsize=12, fontproperties=font_family)
plt.ylabel('人數', fontsize=12, fontproperties=font_family)
plt.title('分數級距/人數統計圖', fontsize=14, fontproperties=font_family)
plt.ylim(0, max(counts) + 2)
plt.grid(axis='y', alpha=0.2)

# 在每個長條上顯示人數
for i, v in enumerate(counts):
    plt.text(i, v + 0.1, str(v), ha='center', va='bottom', fontsize=11)

plt.tight_layout()
plt.savefig('score_chart.png', dpi=300, bbox_inches='tight')
plt.show()

print(f"總學生人數: {len(scores)}")
print(f"分數統計:")
print(f"  最高分: {max(scores)}")
print(f"  最低分: {min(scores)}")
print(f"  平均分: {sum(scores)/len(scores):.2f}")
