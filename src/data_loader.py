import pandas as pd

class EnvDataLoader:
    """环境监测数据加载器：封装数据读取与预处理功能"""
    def __init__(self, file_path):
        self.file_path = file_path
        self.data = None

    def load_data(self):
        """读取CSV数据文件，并完成数据预处理"""
        try:
            self.data = pd.read_csv(self.file_path, encoding='utf-8')
            self.data['date'] = pd.to_datetime(self.data['date'])
            self.data['temperature'].fillna(self.data['temperature'].mean(), inplace=True)
            self.data['humidity'].fillna(self.data['humidity'].mean(), inplace=True)
            self.data['pm25'].fillna(self.data['pm25'].mean(), inplace=True)
            self.data.drop_duplicates(inplace=True)
            print("✅ 环境监测数据加载与预处理完成！")
            return self.data
        except FileNotFoundError:
            print("❌ 错误：数据文件不存在，请检查文件路径！")
            return None

    def get_data_summary(self):
        """返回数据基本摘要信息"""
        if self.data is None:
            print("❌ 请先加载数据！")
            return None
        summary = {
            "数据形状(行,列)": self.data.shape,
            "字段列表": list(self.data.columns),
            "日期范围": (self.data['date'].min(), self.data['date'].max()),
            "监测站点": list(self.data['location'].unique()),
            "缺失值统计": self.data.isnull().sum().to_dict()
        }
        return summary

if __name__ == "__main__":
    loader = EnvDataLoader("../data/env_monitor_data.csv")
    df = loader.load_data()
    print("\n📌 数据集前5行：")
    print(df.head())
    print("\n📌 数据基本摘要：")
    summary = loader.get_data_summary()
    for key, value in summary.items():
        print(f"{key}: {value}")