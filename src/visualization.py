import pandas as pd
import matplotlib.pyplot as plt
from .data_loader import EnvDataLoader

# 设置中文字体，解决中文乱码问题
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

class EnvDataVisualizer:
    """环境监测数据可视化器：封装所有绘图功能"""
    def __init__(self, data):
        self.data = data

    def plot_time_series(self):
        """绘制时间序列趋势图"""
        plt.figure(figsize=(12, 8))
        plt.subplot(3,1,1)
        plt.plot(self.data['date'], self.data['temperature'], 'r-', marker='o', linewidth=2, label='温度(℃)')
        plt.title('环境监测数据时间序列趋势图', fontsize=14, pad=20)
        plt.ylabel('温度(℃)', fontsize=12)
        plt.legend(loc='upper right')
        plt.grid(alpha=0.3)

        plt.subplot(3,1,2)
        plt.plot(self.data['date'], self.data['humidity'], 'b-', marker='s', linewidth=2, label='湿度(%)')
        plt.ylabel('湿度(%)', fontsize=12)
        plt.legend(loc='upper right')
        plt.grid(alpha=0.3)

        plt.subplot(3,1,3)
        plt.plot(self.data['date'], self.data['pm25'], 'g-', marker='^', linewidth=2, label='PM2.5(μg/m³)')
        plt.ylabel('PM2.5(μg/m³)', fontsize=12)
        plt.xlabel('监测日期', fontsize=12)
        plt.legend(loc='upper right')
        plt.grid(alpha=0.3)

        plt.tight_layout()
        plt.savefig("../timeseries_trend.png", dpi=300, bbox_inches='tight')
        plt.close()
        print("✅ 时间序列趋势图已保存：timeseries_trend.png")

    def plot_distribution(self):
        """绘制数据分布直方图"""
        plt.figure(figsize=(10, 6))
        plt.subplot(1,3,1)
        plt.hist(self.data['temperature'], bins=8, color='red', alpha=0.7, edgecolor='black')
        plt.title('温度分布', fontsize=12)
        plt.xlabel('温度(℃)')
        plt.ylabel('天数')

        plt.subplot(1,3,2)
        plt.hist(self.data['humidity'], bins=8, color='blue', alpha=0.7, edgecolor='black')
        plt.title('湿度分布', fontsize=12)
        plt.xlabel('湿度(%)')
        plt.ylabel('天数')

        plt.subplot(1,3,3)
        plt.hist(self.data['pm25'], bins=8, color='green', alpha=0.7, edgecolor='black')
        plt.title('PM2.5分布', fontsize=12)
        plt.xlabel('PM2.5(μg/m³)')
        plt.ylabel('天数')

        plt.tight_layout()
        plt.savefig("../data_distribution.png", dpi=300, bbox_inches='tight')
        plt.close()
        print("✅ 数据分布直方图已保存：data_distribution.png")

    def plot_location_compare(self):
        """绘制站点对比柱状图"""
        loc_mean = self.data.groupby('location')[['temperature', 'humidity', 'pm25']].mean().round(2)
        x = ['站点A', '站点B']
        width = 0.25

        plt.figure(figsize=(10, 6))
        plt.bar([i-width for i in range(len(x))], loc_mean['temperature'], width, label='平均温度(℃)', color='red', alpha=0.7)
        plt.bar(range(len(x)), loc_mean['humidity'], width, label='平均湿度(%)', color='blue', alpha=0.7)
        plt.bar([i+width for i in range(len(x))], loc_mean['pm25'], width, label='平均PM2.5', color='green', alpha=0.7)

        plt.title('监测站点数据对比', fontsize=14)
        plt.xlabel('监测站点', fontsize=12)
        plt.ylabel('数值', fontsize=12)
        plt.xticks(range(len(x)), x)
        plt.legend()
        plt.grid(alpha=0.3, axis='y')

        plt.tight_layout()
        plt.savefig("../location_compare.png", dpi=300, bbox_inches='tight')
        plt.close()
        print("✅ 站点对比图已保存：location_compare.png")

    def plot_all(self):
        """绘制所有图表"""
        self.plot_time_series()
        self.plot_distribution()
        self.plot_location_compare()

if __name__ == "__main__":
    loader = EnvDataLoader("../data/env_monitor_data.csv")
    df = loader.load_data()
    visualizer = EnvDataVisualizer(df)
    visualizer.plot_all()