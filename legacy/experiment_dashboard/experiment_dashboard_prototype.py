import sys
import os
import random
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
import numpy as np
import pyqtgraph as pg
import datetime
import time
import pandas as pd

# 定义全局变量存储数据
data_temp = []
ptr_temp = 0

data_gas = []
ptr_gas = 0

#初始化全局变量
data_balance = []
ptr_balance = 0

#初始化全局变量
data_time = []
ptr_time = 0


class ui_mainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # 初始化主窗体
        self.initUI()

    def initUI(self):
        self.setWindowTitle("机理实验系统界面测试")
        self.resize(800, 600)

        # 添加菜单栏
        self.menu_initUI()
        # 添加工具栏
        self.toolbar_initUI()
        # 添加状态栏
        self.statusbar_initUI()
        # 添加控制仪表盘
        self.dashboard_initUI()

        # 添加窗体中心区域控件
        # 创建一个主控件Qwidget,一个网格布局控件QGridLayout，并将主控件布局设置为网格布局
        self.main_widget = QWidget()
        main_gLayout = QGridLayout()
        main_gLayout.setSpacing(1)
        main_gLayout.setContentsMargins(1,1,1,1)
        main_vLayout =QVBoxLayout()
        self.main_widget.setLayout(main_gLayout)
        self.main_widget.setStyleSheet("QWidget{background-color:red}")

        # 将主窗体ui_mainWindow中传入中心主控件main_widget
        self.setCentralWidget(self.main_widget)

        # 在网格布局main_Layout中添加控件（举例:QWidget)
        # 先创建4个QWidget控件
        self.temp_widget = QWidget()
        # self.temp_widget.resize(1200,1000)
        # self.temp_widget.setStyleSheet("QWidget{border: 1px solid white}")
        # temp_widget.setWindowFlags(Qt.WindowType)
        self.gas_widget = QWidget()
        # self.gas_widget.setStyleSheet("QWidget{background-color:rgb(255,255,255);border: 1px solid white}")
        self.balance_widget = QWidget()
        # self.balance_widget.setStyleSheet("QWidget{background-color:purple;border: 1px solid white}")
        self.history_widget = QWidget()
        # self.history_widget.setStyleSheet("QWidget{background-color:yellow;border: 1px solid white}")

        # 设置网格布局，将4个图形界面置于其中
        main_gLayout.addWidget(self.temp_widget, 0, 0)
        main_gLayout.addWidget(self.gas_widget, 0, 1)
        main_gLayout.addWidget(self.balance_widget, 1, 0)
        main_gLayout.addWidget(self.history_widget, 1, 1)

        #调用初始化函数
        self.temp_initUI()
        self.gas_initUI()
        self.balance_initUI()
        self.history_initUI()
        # self.statusbar_initUI()

        # 创建温控定时器，并启动定时器，绑定信号与槽
        self.timer_curve = QTimer(self)
        self.timer_curve.timeout.connect(self.timeout_updata_cb)
        self.timer_curve.start(500)

        self.exp_info='''试验名称：         球团焙烧试验
试 验 人：        范军
试验单位：         北京科技大学
试样名称：         球团矿
试验开始时间：       2021-03-16 11:23:45 
试验进行时间：       00:47:50 
试验结束时间：       2021-03-16 12:11:35 '''

        # 初始化数据备份文件
        self.write_txtfile(self.exp_info+'\n')
        self.write_txtfile('时间'+'\t'+'温度'+'\t'+'气体'+'\t'+'重量'+'\n')


        self.show()

    # 重写关闭事件方法（closeEvent）
    def closeEvent(self, event):
        # 获取消息框实例的值
        msg = QMessageBox.question(self, "退出警告", "你确定退出吗？请备份数据！", QMessageBox.Yes | QMessageBox.No,
                               QMessageBox.No)  # 这里是固定格式，yes/no不能动
        # 判断消息的返回值
        if msg == QMessageBox.Yes:
            event.accept()
        else:
            event.ignore()

    #初始化主菜单
    def menu_initUI(self):
        mymenu=self.menuBar()

        #添加一级菜单
        file_menu=mymenu.addMenu("文件")
        #添加二级菜单
        self.open_action=QAction("打开",self)
        self.open_action.triggered.connect(self.open_file_cb)
        self.save_action=QAction("保存",self)
        self.export_action=QAction("导出数据",self)
        self.export_action.triggered.connect(self.export_csv_cb)
        file_menu.addAction(self.open_action)
        file_menu.addAction(self.save_action)
        file_menu.addAction(self.export_action)

        self.settings_action=mymenu.addAction("通信参数设置")
        self.settings_action.triggered.connect(self.com_settings_cb)     #绑定信号与槽函数：实例化窗口对象

        exp_menu=mymenu.addMenu("实验")
        self.start_action=QAction("开始实验",self)
        self.stop_action=QAction("停止实验",self)
        exp_menu.addAction(self.start_action)
        exp_menu.addAction(self.stop_action)
        self.start_action.triggered.connect(self.start_action_cb)
        self.stop_action.triggered.connect(self.stop_action_cb)

        exportdata_action=mymenu.addAction("导出数据")
        makereport_action=mymenu.addAction("生成报告")

        help_menu=mymenu.addMenu("帮助")
        #为“帮助”菜单，添加子菜单
        self.faq_action=QAction("FQA",self)
        self.note_action=QAction("系统日志",self)
        self.sethelp_action=QAction("设置说明",self)
        self.exphelp_action=QAction("实验操作规程",self)
        self.contact_action=QAction("联系我们",self)
        help_menu.addAction(self.faq_action)
        help_menu.addAction(self.note_action)
        help_menu.addAction(self.sethelp_action)
        help_menu.addAction(self.exphelp_action)
        help_menu.addAction(self.contact_action)

        about_menu=mymenu.addMenu("关于")
        about_action=QAction("版本说明",self)
        about_menu.addAction(about_action)
        about_action.triggered.connect(self.msgAbout_cb)          #绑定信号与槽函数：弹出版本说明对话框

    def open_file_cb(self):
        filename,filetype=QFileDialog.getOpenFileName(self,"选取文件",os.getcwd(),
                                                      'All Files(*);;Text Files(*.txt)')
        print(filename)
        print(filetype)
        file_type=filename[-3:]
        print(file_type)
        # 这里需要对选择的文件格式进行判断
        if file_type=='txt':
            data=self.read_txtfile(filename)
            print(data)
            #数据加载成功提示
            QMessageBox(QMessageBox.Information, "提示",
                    "数据加载成功！", QMessageBox.Ok, self).show()
        else:
            print('选择文件格式不对！')
            QMessageBox(QMessageBox.Information, "提示",
                        "文件格式不对，请选择txt文件！", QMessageBox.Ok, self).show()

    def read_txtfile(self,filename):
        try:
            with open(filename,'r') as f:
                data=f.read()
            return data
        except Exception as e:
            print('[读取错误]：对应文件不存在或者文件名错误！')
            msgbox = QMessageBox(QMessageBox.Information, "提示", "对应文件不存在或者文件名错误！", QMessageBox.Ok, self)
            msgbox.show()

    def write_txtfile(self,str_data):
        filename=r'C:\Users\Kevin\Desktop\实验数据.txt'
        with open(filename,'a') as f:
            f.write(str_data+'\t')#每个数据后面增加一个制表符

    def export_csv_cb(self):
        today = datetime.datetime.today()
        today_str = str(today)[:10]
        path = r'C:\Users\Kevin\Desktop\实验数据备份%s.csv' % today_str
        data= pd.DataFrame({'时间':data_time[:ptr_time-1],'温度':data_temp[:ptr_temp-1],'气体':data_gas[:ptr_gas-1],'重量':data_balance[:ptr_balance-1]})
        data.to_csv(path,encoding='gbk')

        QMessageBox(QMessageBox.Information, "提示", "文件导出成功！", QMessageBox.Ok, self).show()

    #槽函数
    def msgAbout_cb(self):
        msgbox=QMessageBox(QMessageBox.Information,"版本说明","版本说明对话框激活成功！",QMessageBox.Ok,self)
        msgbox.show()

    def com_settings_cb(self):
        # global win_comset  #将新建窗体做为全局变量，解决闪退的问题
        print("槽函数已调用成功！")
        self.win_comset=Com_settings()

    def start_action_cb(self):
        print("开始实验")
        self.start_action.setEnabled(False)
        self.btn_start_exp.setEnabled(False)
        self.stop_action.setEnabled(True)
        self.btn_stop_exp.setEnabled(True)

        #记录实验开始时间
        self.start_time=datetime.datetime.now()


    def stop_action_cb(self):
        print("停止实验")
        self.stop_action.setEnabled(False)
        self.btn_stop_exp.setEnabled(False)
        self.start_action.setEnabled(True)
        self.btn_start_exp.setEnabled(True)

    #初始化工具栏
    def toolbar_initUI(self):
        self.toolbar=QToolBar(self)
        self.addToolBar(Qt.TopToolBarArea, self.toolbar)
        self.toolbar.addAction(self.open_action)
        self.toolbar.addAction(self.start_action)
        self.toolbar.addAction(self.stop_action)
        self.toolbar.addAction(self.settings_action)
        self.dashboard_action=QAction("数据仪表盘",self)
        self.toolbar.addAction(self.dashboard_action)
        self.dashboard_action.triggered.connect(self.dashboard_show_cb)

    #初始化控制仪表盘
    def dashboard_initUI(self):
        self.dashboard=QDockWidget(self)
        self.dashboard.setWindowTitle("数据仪表盘")
        self.addDockWidget(Qt.RightDockWidgetArea,self.dashboard)
        self.dashboard.setFloating(False)

        self.newWidget=QWidget()
        self.dashboard.setWidget(self.newWidget)

        self.label_temp=QLabel("当前温度")
        self.le_temp=QLineEdit()

        self.label_flow=QLabel("当前流量",self.dashboard)
        self.le_flow=QLineEdit(self.dashboard)

        self.label_weight=QLabel("当前重量",self.dashboard)
        self.le_weight=QLineEdit(self.dashboard)

        self.label_lostweight=QLabel("失重重量",self.dashboard)
        self.le_lostweight=QLineEdit(self.dashboard)

        self.label_start_time=QLabel("开始时间",self.dashboard)
        self.le_start_time=QLineEdit(self.dashboard)

        self.label_exp_time=QLabel("试验时长",self.dashboard)
        self.le_exp_time=QLineEdit(self.dashboard)

        self.btn_start_exp=QPushButton("开始实验",self.dashboard)
        self.btn_stop_exp=QPushButton("停止实验",self.dashboard)

        self.btn_start_exp.clicked.connect(self.start_action_cb)
        self.btn_stop_exp.clicked.connect(self.stop_action_cb)

        dock_gLayout=QGridLayout()
        # dock_gLayout.setSpacing(1)
        dock_gLayout.addWidget(self.label_temp,0,0)
        dock_gLayout.addWidget(self.le_temp,0,1)
        dock_gLayout.addWidget(self.label_flow,1,0)
        dock_gLayout.addWidget(self.le_flow,1,1)
        dock_gLayout.addWidget(self.label_weight,2,0)
        dock_gLayout.addWidget(self.le_weight,2,1)
        dock_gLayout.addWidget(self.label_lostweight,3,0)
        dock_gLayout.addWidget(self.le_lostweight,3,1)
        dock_gLayout.addWidget(self.label_start_time,4,0)
        dock_gLayout.addWidget(self.le_start_time,4,1)
        dock_gLayout.addWidget(self.label_exp_time,5,0)
        dock_gLayout.addWidget(self.le_exp_time,5,1)
        dock_gLayout.addWidget(self.btn_start_exp,6,0)
        dock_gLayout.addWidget(self.btn_stop_exp,6,1)
        self.newWidget.setLayout(dock_gLayout)

    # 显示仪表盘
    def dashboard_show_cb(self):
        self.dashboard.show()

    #初始化状态栏
    def statusbar_initUI(self):
        # File Menus & Status Bar:
        self.statusBar().showMessage('准备中...')

        self.progressBar = QProgressBar()
        self.label = QLabel("正在计算：")

        self.statusBar().addPermanentWidget(self.label)
        self.statusBar().addPermanentWidget(self.progressBar)

        # This is simply to show the bar
        self.progressBar.setGeometry(0, 0, 50, 2)
        self.progressBar.setRange(0, 100)  # 设置进度条的范围
        self.progressBar.setValue(20)

    #温控曲线界面初始化方法
    def temp_initUI(self):
        # 在temp_widget中添加按钮控件和Plot控件
        self.btn1 = QPushButton("最大化窗口", self.main_widget)
        self.btn1.setStyleSheet("QPushButton{color:white;background-color:green}")

        self.btn2 = QPushButton("高级设置", self.main_widget)
        self.btn2.setStyleSheet("QPushButton{color:white;background-color:green}")

        # self.lbl_temp=QLabel("当前温度Pv(℃) %s" % data_temp[ptr_temp-1])

        self.temp_win = pg.GraphicsLayoutWidget()
        self.temp_plot = self.temp_win.addPlot()
        self.temp_plot.setClipToView(True)
        self.temp_curve = self.temp_plot.plot()

        # 为temp_widget控件设置网格布局
        temp_Layout = QGridLayout()

        # 设置temp_Layout属性：单元格间距为1，离边框内容上、下、左、右距离都为1
        temp_Layout.setSpacing(1)
        temp_Layout.setContentsMargins(1,1,1,1)
        self.temp_widget.setLayout(temp_Layout)
        temp_Layout.addWidget(self.temp_win, 0, 0, 2, 3)
        # temp_Layout.addWidget(self.lbl_temp,2,0)
        temp_Layout.addWidget(self.btn1, 2, 1)
        temp_Layout.addWidget(self.btn2, 2, 2)

    # 气体曲线界面初始化方法
    def gas_initUI(self):
        # 在gas_widget中添加按钮控件和Plot控件
        self.btn3 = QPushButton("最大化", self.gas_widget)
        self.btn3.setStyleSheet("QPushButton{color:white;background-color:green}")

        self.btn4 = QPushButton("高级", self.gas_widget)
        self.btn4.setStyleSheet("QPushButton{color:white;background-color:green}")

        # 创建气体绘图窗口
        self.gas_win = pg.GraphicsLayoutWidget()
        self.gas_plot = self.gas_win.addPlot()
        self.gas_plot.setClipToView(True)
        self.gas_curve = self.gas_plot.plot()

        # 为gas_widget控件设置网格布局
        gas_Layout = QGridLayout()
        gas_Layout.setSpacing(1)
        gas_Layout.setContentsMargins(1,1,1,1)
        self.gas_widget.setLayout(gas_Layout)
        gas_Layout.addWidget(self.gas_win, 0, 0, 2, 3)
        gas_Layout.addWidget(self.btn3, 2, 1)
        gas_Layout.addWidget(self.btn4, 2, 2)

    # 重量曲线界面初始化方法
    def balance_initUI(self):
        # 在balance_widget中添加按钮控件和Plot控件
        self.btn5 = QPushButton("最大化", self.balance_widget)
        self.btn5.setStyleSheet("QPushButton{color:white;background-color:purple}")

        self.btn6 = QPushButton("去皮", self.balance_widget)
        self.btn6.setStyleSheet("QPushButton{color:white;background-color:purple}")

        # 创建气体绘图窗口
        self.balance_win = pg.GraphicsLayoutWidget()
        self.balance_plot = self.balance_win.addPlot()
        self.balance_plot.setClipToView(True)
        self.balance_curve = self.balance_plot.plot()

        # 为balance_widget控件设置网格布局
        balance_Layout = QGridLayout()
        balance_Layout.setSpacing(1)
        balance_Layout.setContentsMargins(1,1,1,1)

        self.balance_widget.setLayout(balance_Layout)
        balance_Layout.addWidget(self.balance_win, 0, 0, 2, 3)
        balance_Layout.addWidget(self.btn5, 2, 1)
        balance_Layout.addWidget(self.btn6, 2, 2)

    def history_initUI(self):
        # 创建（实例化Tableview表格）表格
        # self.history_table=Table()
        # 在gas_widget中添加按钮控件和Plot控件
        self.btn7 = QPushButton("最大化", self.main_widget)
        self.btn7.setStyleSheet("QPushButton{color:white;background-color:green}")

        self.btn8 = QPushButton("高级", self.main_widget)
        self.btn8.setStyleSheet("QPushButton{color:white;background-color:green}")

        # 创建历史数据窗口
        self.history_win = Table()  ##############################封装成Table()类

        # 为history_widget控件设置网格布局
        history_Layout = QGridLayout()
        history_Layout.setSpacing(1)
        history_Layout.setContentsMargins(1,1,1,1)
        self.history_widget.setLayout(history_Layout)
        history_Layout.addWidget(self.btn7, 2, 1)
        history_Layout.addWidget(self.btn8, 2, 2)
        history_Layout.addWidget(self.history_win, 0, 0, 2, 3)

    def timeout_updata_cb(self):
        self.timeout_exp_time()
        self.timeout_temp_curve()
        self.timeout_gas_curve()
        self.timeout_balance_curve()
        self.timeout_history_table()
        self.timeout_dashboard_data()
        self.timeout_data_backup()
        self.statusBar().showMessage(str(ptr_temp))
        # self.statusBar().showMessage(self.time_now)
        # print('时间',data_time)
        # print('温度',data_temp)

    # 更新实验时间
    def timeout_exp_time(self):
        global data_time, ptr_time
        # 按照正态分布模型生成一个随机数
        time_now = time.strftime('%H:%M:%S', time.localtime(time.time()))
        # timeshow = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(time.time()))  # 获取当前时间 ，并以当前格式显示

        data_time.append(time_now)
        self.le_start_time.setText(str(time_now))

        # 调用一次update方法，累加一次
        ptr_time += 1

        print('时间计数：%s' % str(ptr_time))
        print('时间：%s' % str(data_time[ptr_time - 1]))

    def timeout_temp_curve(self):
        global data_temp, ptr_temp
        # 生成一个随机数
        random_data = random.randint(0,10)
        data_temp.append(random_data)
        # 调用一次update方法，累加一次
        ptr_temp += 1

        self.temp_curve.setData(data_temp[:ptr_temp-1])
        print('温度计数：%s'%str(ptr_temp))
        print('温度:%s'%str(data_temp[ptr_temp-1]))


    def timeout_gas_curve(self):
        global data_gas, ptr_gas
        # 生成一个随机数
        random_data = random.randint(0,10)
        data_gas.append(random_data)
        # 调用一次update方法，累加一次
        ptr_gas += 1

        self.gas_curve.setData(data_gas[:ptr_gas-1])
        print('气体计数：%s'%str(ptr_gas))
        print('气体:%s'%str(data_gas[ptr_gas-1]))


    def timeout_balance_curve(self):
        global data_balance, ptr_balance
        # 生成一个随机数
        random_data = random.randint(0,10)
        data_balance.append(random_data)
        # 调用一次update方法，累加一次
        ptr_balance += 1

        self.balance_curve.setData(data_balance[:ptr_balance-1])
        print('重量计数：%s'%str(ptr_balance))
        print('重量:%s'%str(data_balance[ptr_balance-1]))

    def timeout_data_backup(self):
        # 第一次写入，此语句放在初始化过程中一次完成
        # self.write_txtfile('时间'+'\t'+'温度'+'\t'+'气体'+'\t'+'重量'+'\n')
        self.write_txtfile(str(data_time[ptr_time - 1]))
        self.write_txtfile(str(data_temp[ptr_temp-1]))
        self.write_txtfile(str(data_gas[ptr_gas-1]))
        self.write_txtfile(str(data_balance[ptr_balance-1]))
        self.write_txtfile('\n'+'-'*50+'\n')



    # Todo 添加数据
    def timeout_history_table(self):
        self.history_win.model.appendRow([
            QStandardItem(str(ptr_time)),
            QStandardItem(str(data_time[ptr_time - 1])),
            QStandardItem(str(data_temp[ptr_temp-1])),
            QStandardItem(str(data_gas[ptr_gas-1])),
            QStandardItem(str(data_balance[ptr_balance-1])),
        ])

        # 将光标移动到当前数值行
        self.history_win.tableView.scrollToBottom()

    # 更新数据仪表盘状态数据
    def timeout_dashboard_data(self):
        self.le_temp.setText("{:.2f}".format(data_temp[ptr_temp-1]))
        self.le_flow.setText("{:.2f}".format(data_gas[ptr_gas-1]))
        self.le_weight.setText("{:.2f}".format(data_balance[ptr_balance-1]))






class Table(QWidget):
    def __init__(self,parent=None):
        super(Table, self).__init__(parent)
        #设置标题与初始大小
        self.setWindowTitle('QTableView表格视图的例子')
        self.resize(500,300)

        #设置数据层次结构，4行4列
        self.model=QStandardItemModel()
        self.model.setHorizontalHeaderLabels(['序号','时间','温度Pv/℃','气体Pv/L/min','重量/g'])#设置水平方向四个头标签文本内容

        #Todo 实例化表格视图，设置模型为自定义的模型
        self.tableView=QTableView()
        self.tableView.setModel(self.model)

        #Todo 表格填满窗口
        #水平方向标签拓展剩下的窗口部分，填满表格
        self.tableView.horizontalHeader().setStretchLastSection(True)
        #水平方向，表格大小拓展到适当的尺寸
        self.tableView.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        #设置布局
        layout=QVBoxLayout()
        layout.addWidget(self.tableView)
        self.setLayout(layout)

# 创建一个类，封装数据为仪表盘，窗体
class data_dashboard(QWidget):
    pass

#创建一个类，封装设置窗口
class Com_settings(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
    def initUI(self):
        self.setWindowTitle("通信参数设置")
        icon=QIcon('./img/setting.png')
        self.setWindowIcon(icon)
        self.resize(460,250)

        #Todo 温控仪参数设置
        temp_box=QGroupBox(self)
        temp_box.setTitle("温控仪设置")
        temp_box.resize(120,190)
        temp_box.move(20,20)
        fLayout1=QFormLayout(self)
        lb_port1=QLabel("串口号",temp_box)
        lb_baut1=QLabel("波特率",temp_box)
        lb_databit1=QLabel("数据位",temp_box)
        lb_crcbit1=QLabel("校验位",temp_box)
        lb_stopbit1=QLabel("停止位",temp_box)

        comboBox_port1 = QComboBox()
        list_port1 = ["COM1", "COM2", "COM3", "COM4"]
        comboBox_port1.addItems(list_port1)

        comboBox_baut1 = QComboBox()
        list_baut1 = ["300", "2400", "9600", "38400"]
        comboBox_baut1.addItems(list_baut1)

        comboBox_databit1 = QComboBox()
        list_databit1 = ["5", "6", "7", "8"]
        comboBox_databit1.addItems(list_databit1)

        comboBox_crcbit1 = QComboBox()
        list_crcbit1 = ["NONE", "ODD", "EVEN"]
        comboBox_crcbit1.addItems(list_crcbit1)

        comboBox_stopbit1 = QComboBox()
        list_stopbit1 = ['1', '1.5', '2']
        comboBox_stopbit1.addItems(list_stopbit1)

        fLayout1.addRow(lb_port1,comboBox_port1)
        fLayout1.addRow(lb_baut1,comboBox_baut1)
        fLayout1.addRow(lb_databit1,comboBox_databit1)
        fLayout1.addRow(lb_crcbit1,comboBox_crcbit1)
        fLayout1.addRow(lb_stopbit1,comboBox_stopbit1)

        temp_box.setLayout(fLayout1)

        # Todo 气体流量控制参数设置
        gas_box = QGroupBox(self)
        gas_box.setTitle("气体MFC设置")
        gas_box.move(170, 20)
        gas_box.resize(120,190)

        fLayout2 = QFormLayout(self)
        lb_gas=QLabel("气体",gas_box)
        lb_port2 = QLabel("串口号", gas_box)
        lb_baut2 = QLabel("波特率", gas_box)
        lb_databit2 = QLabel("数据位", gas_box)
        lb_crcbit2 = QLabel("校验位", gas_box)
        lb_stopbit2 = QLabel("停止位", gas_box)

        comboBox_gas=QComboBox()
        list_gas=["CO","CO2","H2","O2","Ar"]
        comboBox_gas.addItems(list_gas)

        comboBox_port2 = QComboBox()
        list_port2=["COM1","COM2","COM3","COM4"]
        comboBox_port2.addItems(list_port2)

        comboBox_baut2 = QComboBox()
        list_baut2=["300","2400","9600","38400"]
        comboBox_baut2.addItems(list_baut2)

        comboBox_databit2 = QComboBox()
        list_databit2=["5","6","7","8"]
        comboBox_databit2.addItems(list_databit2)

        comboBox_crcbit2 = QComboBox()
        list_crcbit2=["NONE","ODD","EVEN"]
        comboBox_crcbit2.addItems(list_crcbit2)

        comboBox_stopbit2 = QComboBox()
        list_stopbit2=['1','1.5','2']
        comboBox_stopbit2.addItems(list_stopbit2)

        fLayout2.addRow(lb_gas, comboBox_gas)
        fLayout2.addRow(lb_port2, comboBox_port2)
        fLayout2.addRow(lb_baut2, comboBox_baut2)
        fLayout2.addRow(lb_databit2, comboBox_databit2)
        fLayout2.addRow(lb_crcbit2, comboBox_crcbit2)
        fLayout2.addRow(lb_stopbit2, comboBox_stopbit2)

        gas_box.setLayout(fLayout2)

        # Todo 天平控制参数设置
        balance_box = QGroupBox(self)
        balance_box.setTitle("天平设置")
        balance_box.move(320, 20)
        balance_box.resize(120, 190)

        fLayout3 = QFormLayout(self)
        lb_port3 = QLabel("串口号", balance_box)
        lb_baut3 = QLabel("波特率", balance_box)
        lb_databit3 = QLabel("数据位", balance_box)
        lb_crcbit3 = QLabel("校验位", balance_box)
        lb_stopbit3 = QLabel("停止位", balance_box)

        comboBox_port3 = QComboBox()
        list_port3 = ["COM1", "COM2", "COM3", "COM4"]
        comboBox_port3.addItems(list_port3)

        comboBox_baut3 = QComboBox()
        list_baut3 = ["300", "2400", "9600", "38400"]
        comboBox_baut3.addItems(list_baut3)

        comboBox_databit3 = QComboBox()
        list_databit3 = ["5", "6", "7", "8"]
        comboBox_databit3.addItems(list_databit3)

        comboBox_crcbit3 = QComboBox()
        list_crcbit3 = ["NONE", "ODD", "EVEN"]
        comboBox_crcbit3.addItems(list_crcbit3)

        comboBox_stopbit3 = QComboBox()
        list_stopbit3 = ['1', '1.5', '2']
        comboBox_stopbit3.addItems(list_stopbit3)

        fLayout3.addRow(lb_port3, comboBox_port3)
        fLayout3.addRow(lb_baut3, comboBox_baut3)
        fLayout3.addRow(lb_databit3, comboBox_databit3)
        fLayout3.addRow(lb_crcbit3, comboBox_crcbit3)
        fLayout3.addRow(lb_stopbit3, comboBox_stopbit3)

        balance_box.setLayout(fLayout3)

        self.show()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    mainW = ui_mainWindow()
    sys.exit(app.exec_())
