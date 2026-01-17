import pandas as pd
from .data_loader import EnvDataLoader

class EnvDataAnalyzer:
    """环境监测数据分析器：封装所有数据分析功能"""
    def __init__(self, data):
        self.data = data
        self.result = {}

    def basic_statistics(self):
        """基础统计分析：均值、中位数、标准差、极值"""
        stats = self.data[['temperature', 'humidity', 'pm25']].describe().round(2)
        self.result['基础统计'] = stats
        return stats

    def location_analysis(self):
        """按站点分组分析"""
        loc_stats = self.data.groupby('location')[['temperature', 'humidity', 'pm25']].agg(['mean', 'std', 'max']).round(2)
        self.result['站点分组分析'] = loc_stats
        return loc_stats

    def air_quality_evaluation(self):
        """空气质量评估：PM2.5分级"""
        def get_air_quality(pm25):
            if pm25 <= 35:
                return "优"
            elif pm25 <= 75:
                return "良"
            else:
                return "轻度污染"
        self.data['air_quality'] = self.data['pm25'].apply(get_air_quality)
        quality_count = self.data['air_quality'].value_counts()
        good_days = quality_count.get("优", 0) + quality_count.get("良", 0)
        good_ratio = f"{(good_days / len(self.data)) * 100:.1f}%"
        self.result['空气质量评估'] = {"等级分布": quality_count, "优良天数占比": good_ratio}
        return self.result['空气质量评估']

    def temperature_analysis(self):
        """温度极值分析"""
        high_temp_days = len(self.data[self.data['temperature'] >= 30])
        low_temp_days = len(self.data[self.data['temperature'] <= 20])
        max_temp_date = self.data.loc[self.data['temperature'].idxmax(), 'date']
        min_temp_date = self.data.loc[self.data['temperature'].idxmin(), 'date']
        self.result['温度极值分析'] = {
            "高温天数(≥30℃)": high_temp_days,
            "低温天数(≤20℃)": low_temp_days,
            "最高温日期": max_temp_date,
            "最低温日期": min_temp_date,
            "最高温度": round(self.data['temperature'].max(), 2),
            "最低温度": round(self.data['temperature'].min(), 2)
        }
        return self.result['温度极值分析']

    def full_analysis(self):
        """执行全量分析并打印"""
        print("="*60)
        print("📊 环境监测数据全量分析报告")
        print("="*60)
        print("\n【1】基础统计分析")
        print(self.basic_statistics())
        print("\n【2】监测站点分组分析")
        print(self.location_analysis())
        print("\n【3】空气质量评估")
        print(self.air_quality_evaluation())
        print("\n【4】温度极值分析")
        print(self.temperature_analysis())
        print("="*60)

if __name__ == "__main__":
    loader = EnvDataLoader("../data/env_monitor_data.csv")
    df = loader.load_data()
    analyzer = EnvDataAnalyzer(df)
    analyzer.full_analysis()