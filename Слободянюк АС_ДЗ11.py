import json
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Загрузка данных
with open('botsv1.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Извлечение полей result
records = [item['result'] for item in data]

# Создание DataFrame
df = pd.DataFrame(records)

# Нормализация: приведение EventCode к числовому типу
df['EventCode'] = pd.to_numeric(df['EventCode'], errors='coerce')
df = df.dropna(subset=['EventCode'])

# 2. Определение подозрительных EventID
suspicious_ids = [4625, 4648, 4672, 4688, 4698, 4703, 4720, 4732, 4740,
    4776, 4798, 5140, 5145, 4656]

# Фильтрация
df_susp = df[df['EventCode'].isin(suspicious_ids)]

# 3. Выбор топ-10
top = df_susp['EventCode'].value_counts().head(10)

# 4. Постраение графика
plt.figure(figsize=(10, 6))
sns.barplot(x=top.values, y=top.index.astype(str), hue=top.index.astype(str), palette='Reds_r', legend=False)
plt.title('Топ-10 подозрительных событий WinEventLog')
plt.xlabel('Количество')
plt.ylabel('Event ID')
plt.tight_layout()
plt.savefig('top10_event.png')
plt.show()

# Вывод уникальных EventID для информации
print("Уникальные EventID в исходных данных:", sorted(df['EventCode'].unique()))