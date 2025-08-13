## 快速部署指南
### 步骤1: 环境准备 1.1 安装Anaconda
```
# 下载并安装Anaconda
# 访问: https://www.anaconda.com/download/
# 选择Windows版本下载安装
``` 1.2 安装CUDA Toolkit
```
# 下载CUDA 11.3
# 访问: https://developer.nvidia.com/cuda-11.3.
0-download-archive
# 选择Windows x86_64版本
``` 1.3 验证CUDA安装
```
nvidia-smi
nvcc --version
```
### 步骤2: 项目环境配置 2.1 创建虚拟环境
```
# 打开Anaconda Prompt
conda create -n livetalking python=3.10
conda activate livetalking
``` 2.2 安装PyTorch
```
# 安装PyTorch (CUDA 11.3版本)
conda install pytorch==1.12.1 torchvision==0.13.1 
torchaudio==0.12.1 cudatoolkit=11.3 -c pytorch
``` 2.3 克隆项目
```
# 克隆项目到本地
git clone https://github.com/lipku/LiveTalking.git
cd LiveTalking
``` 2.4 安装Python依赖
```
# 安装项目依赖
pip install -r requirements.txt
```
### 步骤3: 模型文件准备 3.1 创建模型目录
```
# 在项目根目录下创建模型文件夹
mkdir models
mkdir data\avatars
``` 3.2 下载预训练模型
根据需要下载对应的数字人模型：

ERNeRF模型 :

- 将预训练模型放置到 data/pretrained/ 目录
- 确保 ngp_kf.pth 文件存在
MuseTalk模型 :

- 下载MuseTalk相关模型文件
- 放置到 models/ 目录
Wav2Lip模型 :

- 下载 wav2lip.pth 模型文件
- 放置到 models/ 目录
### 步骤4: 配置文件设置 4.1 创建环境变量文件
```
# 在项目根目录创建 .env 文件
echo. > .env
```
在 .env 文件中添加必要的API密钥：

```
# OpenAI API配置
OPENAI_API_KEY=your_openai_api_key_here

# 阿里云DashScope API配置
DASHSCOPE_API_KEY=your_dashscope_api_key_here

# 其他TTS服务配置
TTS_SERVER=http://127.0.0.1:9880
``` 4.2 配置数字人数据
```
# 复制示例配置文件
copy data\custom_config.json data\my_config.json
```
编辑 data/my_config.json ：

```
[
   {
        "audiotype": 2, 
        "imgpath": "data/avatars/your_avatar", 
        "audiopath": "data/avatars/your_audio.wav"
    }
]
```
### 步骤5: 启动服务 5.1 基础启动命令
```
# 激活环境
conda activate livetalking

# 启动ERNeRF模型服务
python app.py --model ernerf --transport webrtc
``` 5.2 启动不同数字人模型
启动MuseTalk模型 :

```
python app.py --model musetalk --transport webrtc 
--avatar_id your_avatar
```
启动Wav2Lip模型 :

```
python app.py --model wav2lip --transport webrtc 
--avatar_id your_avatar
```
启动Ultralight模型 :

```
python app.py --model ultralight --transport webrtc 
--avatar_id your_avatar
``` 5.3 高级启动参数
```
# 完整启动命令示例
python app.py \
  --model ernerf \
  --transport webrtc \
  --listenport 8010 \
  --max_session 4 \
  --tts edgetts \
  --asr_model cpierse/wav2vec2-large-xlsr-53-esperanto \
  --fps 25 \
  --W 512 \
  --H 512
```
### 步骤6: 访问服务 6.1 Web界面访问
服务启动后，在浏览器中访问：

- WebRTC模式 : http://localhost:8010/webrtcapi.html
- RTMP模式 : http://localhost:8010/echoapi.html
- RTC推流模式 : http://localhost:8010/rtcpushapi.html 6.2 API接口测试
```
# 测试文本对话接口
curl -X POST http://localhost:8010/human \
  -H "Content-Type: application/json" \
  -d '{"text": "你好", "type": "chat", "sessionid": 0}'
```
## 🔧 常见问题解决
### 问题1: CUDA相关错误
```
# 检查CUDA版本兼容性
python -c "import torch; print(torch.cuda.is_available())"
python -c "import torch; print(torch.version.cuda)"
```
解决方案 :

- 确保CUDA版本与PyTorch版本匹配
- 重新安装对应版本的PyTorch
### 问题2: 模型加载失败
症状 : 提示模型文件不存在

解决方案 :

- 检查模型文件路径是否正确
- 确保模型文件完整下载
- 验证文件权限
### 问题3: 端口占用
症状 : 启动时提示端口被占用

解决方案 :

```
# 查看端口占用
netstat -ano | findstr :8010

# 使用不同端口启动
python app.py --listenport 8011
```
### 问题4: 内存不足
症状 : CUDA out of memory错误

解决方案 :

- 减少batch_size参数
- 降低视频分辨率
- 关闭其他GPU占用程序
## 📊 性能优化建议
### 1. GPU优化
```
# 启动时指定GPU
set CUDA_VISIBLE_DEVICES=0
python app.py --model ernerf
```
### 2. 内存优化
```
# 使用混合精度训练
python app.py --model ernerf --fp16
```
### 3. 网络优化
```
# 调整视频质量参数
python app.py --model ernerf --W 256 --H 256 --fps 15
```
## 🔒 安全配置
### 1. API密钥管理
- 将所有API密钥放在 .env 文件中
- 确保 .env 文件不被提交到版本控制
- 定期更换API密钥
### 2. 网络安全
```
# 仅允许本地访问
python app.py --listenport 8010 --host 127.0.0.1
```
### 3. 防火墙配置
- 在Windows防火墙中允许Python程序访问网络
- 仅开放必要的端口
## 📝 日志和监控
### 1. 启用详细日志
```
# 启动时启用调试模式
set PYTHONPATH=%PYTHONPATH%;.
python app.py --model ernerf --verbose
```
### 2. 性能监控
```
# 监控GPU使用情况
nvidia-smi -l 1

# 监控系统资源
tasklist /fi "imagename eq python.exe"
```
## 🚀 生产环境部署
### 1. 服务化部署
可以使用Windows服务管理器将LiveTalking注册为系统服务：

```
# 安装pywin32
pip install pywin32

# 创建服务脚本
# 参考项目中的service示例
```
### 2. 负载均衡
对于高并发场景，建议：

- 使用nginx进行负载均衡
- 部署多个LiveTalking实例
- 配置会话粘性
### 3. 监控告警
- 集成Prometheus监控
- 配置Grafana仪表板
- 设置关键指标告警
## 📞 技术支持
如果在部署过程中遇到问题，可以：

1. 1.
   查看项目GitHub Issues
2. 2.
   参考官方文档
3. 3.
   加入技术交流群
部署完成！ 🎉 现在您可以开始使用LiveTalking实时数字人系统了。