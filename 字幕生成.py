import whisper
from whisper.utils import get_writer

LAN = "en"


def transcribe_task(video, subtitles_path):
    # 模型(base,tiny,small等)，指定计算为gpu加速(或device="cpu")
    model = whisper.load_model("base", device="mps")
    # 字幕生成，不指定语言则自动识别，显示进度条
    result = model.transcribe(video, language=LAN, verbose=False)
    # 输出格式和目录
    srt_writer = get_writer("srt", subtitles_path)
    # 输出和视频同名的字幕
    srt_writer(result, video)


if __name__ == '__main__':
    # 视频文件，去除双引号、单引号和空格等
    video_file = input("请输入视频完整路径：").replace("'", "").replace('"', "").strip()
    # 文件存放的目录
    output_path = "/".join(video_file.split('/')[:-1])
    output_info = transcribe_task(video_file, output_path)

    print(output_info)

'''
语言	全称写（推荐）	ISO 简写代码
--------------------------------
中文	"Chinese"	"zh"
英语	"English"	"en"
日语	"Japanese"	"ja"
韩语	"Korean"	"ko"
法语	"French"	"fr"
德语	"German"	"de"
西语    "Spanish"	"es"
'''

'''
模型名称	相对大小	显存/内存需求	速度	适用场景
tiny	    最小	    ~1 GB	    极快	性能非常吃紧的老旧电脑、对准确率要求极低、仅需大致关键词的场景
base	    小	        ~1 GB	    快      日常快速测试、英语等主流语言的简单转写
small	    中等	    ~2 GB	    中等	性价比最高，在准确率和速度之间平衡得很好，推荐日常主力使用
medium	    较大	    ~5 GB	    较慢	需要较高准确率、背景音较杂、或者涉及方言/专业术语的音频
large   	最大	    ~10 GB	    慢	    最高精度，支持多语种翻译和复杂音频的精准转写（MacBook M2 运行效果不错）
turbo	    特殊	    ~6 GB	    快	    官方针对实时和快速转写优化的版本，速度接近 small，但精度接近 large
'''
