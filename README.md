# 带源码溯源和安全修订动作的表单前端

表单公共章节、辖区实例和编辑器对接数据。工作区包含可模拟的未保存缓冲区。

数据约定见 [资料协议](protocol.md)。项目资料使用 Python 3.11 标准库读取，无需安装依赖。仓库保留的是资料和接口约定。

在项目根目录运行 `python3 inspect_inputs.py` 查看资料并检查文件关联，运行 `python3 -m unittest discover -s tests -v` 核验资料的格式和完整性。
