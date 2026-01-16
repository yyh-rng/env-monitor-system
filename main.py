# main.py 项目主运行入口
from src.data_loader import EnvDataLoader
from src.data_analysis import EnvDataAnalyzer
from src.visualization import EnvDataVisualizer

if __name__ == "__main__":
    print("🚀 环境监测数据分析系统 启动运行...")
    # 1. 加载并预处理数据
    loader = EnvDataLoader("./data/env_monitor_data.csv")
    df = loader.load_data()
    if df is None:
        exit()

    # 2. 执行全量数据分析并打印报告
    analyzer = EnvDataAnalyzer(df)
    analyzer.full_analysis()

    # 3. 生成所有可视化图表并保存
    visualizer = EnvDataVisualizer(df)
    visualizer.plot_all()

    print("\n🎉 系统运行完成！所有分析报告和图表已生成完毕！")