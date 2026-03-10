"""
字幕生成 Skill
功能：生成SRT/ASS字幕文件
"""

from typing import Dict, List, Optional
from datetime import datetime
import json
import uuid


class SubtitleSkill:
    """字幕生成Skill"""
    
    name = "subtitle_skill"
    version = "1.0.0"
    description = "生成SRT/ASS字幕文件"
    
    metadata = {
        "skill_name": "subtitle_skill",
        "version": "1.0.0",
        "description": "生成SRT/ASS字幕文件",
        "input_schema": {
            "type": "object",
            "properties": {
                "text": {"type": "string", "description": "字幕文本"},
                "duration": {"type": "integer", "description": "总时长(秒)"},
                "format": {
                    "type": "string",
                    "enum": ["srt", "ass", "vtt"],
                    "default": "srt"
                },
                "style": {"type": "object", "description": "字幕样式"}
            },
            "required": ["text", "duration"]
        },
        "output_schema": {
            "type": "object",
            "properties": {
                "success": {"type": "boolean"},
                "data": {"type": "object"}
            }
        },
        "timeout": 30
    }
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
    
    async def execute(self, params: Dict) -> Dict:
        text = params.get("text", "")
        duration = params.get("duration", 60)
        format_type = params.get("format", "srt")
        style = params.get("style", {})
        
        if not text:
            return {"success": False, "message": "Text is required"}
        
        # 分句
        sentences = self._split_sentences(text)
        
        # 计算每个句子时长
        total_chars = len(text)
        char_per_second = total_chars / duration if duration > 0 else 3
        
        subtitles = []
        current_time = 0
        
        for i, sentence in enumerate(sentences):
            sentence_duration = max(2, int(len(sentence) / char_per_second))
            
            subtitles.append({
                "index": i + 1,
                "start_time": self._format_time(current_time, format_type),
                "end_time": self._format_time(current_time + sentence_duration, format_type),
                "text": sentence.strip()
            })
            
            current_time += sentence_duration
        
        # 生成字幕文件内容
        if format_type == "srt":
            content = self._generate_srt(subtitles)
        elif format_type == "vtt":
            content = self._generate_vtt(subtitles)
        else:
            content = self._generate_ass(subtitles, style)
        
        task_id = str(uuid.uuid4())
        
        return {
            "success": True,
            "data": {
                "task_id": task_id,
                "format": format_type,
                "subtitles": subtitles,
                "subtitle_count": len(subtitles),
                "content": content,
                "file_url": f"https://storage.example.com/subtitles/{task_id}.{format_type}",
                "file_path": f"/storage/subtitles/{task_id}.{format_type}",
                "created_at": datetime.now().isoformat()
            }
        }
    
    def _split_sentences(self, text: str) -> List[str]:
        """分句"""
        import re
        # 按标点分句
        sentences = re.split(r'[。！？\n]+', text)
        return [s.strip() for s in sentences if s.strip()]
    
    def _format_time(self, seconds: int, format_type: str) -> str:
        """格式化时间"""
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        secs = seconds % 60
        
        if format_type == "srt":
            return f"{hours:02d}:{minutes:02d}:{secs:02d},000"
        elif format_type == "vtt":
            return f"{hours:02d}:{minutes:02d}:{secs:02d}.000"
        else:
            return f"{hours:02d}:{minutes:02d}:{secs:02d}.00"
    
    def _generate_srt(self, subtitles: List[Dict]) -> str:
        """生成SRT格式"""
        lines = []
        for sub in subtitles:
            lines.append(str(sub["index"]))
            lines.append(f"{sub['start_time']} --> {sub['end_time']}")
            lines.append(sub["text"])
            lines.append("")
        return "\n".join(lines)
    
    def _generate_vtt(self, subtitles: List[Dict]) -> str:
        """生成VTT格式"""
        lines = ["WEBVTT", ""]
        for sub in subtitles:
            lines.append(f"{sub['start_time']} --> {sub['end_time']}")
            lines.append(sub["text"])
            lines.append("")
        return "\n".join(lines)
    
    def _generate_ass(self, subtitles: List[Dict], style: Dict) -> str:
        """生成ASS格式"""
        lines = [
            "[Script Info]",
            "Title: AI Generated Subtitles",
            "ScriptType: v4.00+",
            "Collisions: Normal",
            "PlayDepth: 0",
            "",
            "[V4+ Styles]",
            "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
            f"Style: Default,Arial,20,&H00FFFFFF,&H000000FF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,2,2,2,10,10,10,1",
            "",
            "[Events]",
            "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"
        ]
        
        for sub in subtitles:
            start = sub["start_time"].replace(",", ".")
            end = sub["end_time"].replace(",", ".")
            text = sub["text"].replace("\n", "\\N")
            lines.append(f"Dialogue: 0,{start},{end},Default,,0,0,0,,{text}")
        
        return "\n".join(lines)


def create_skill(config: Optional[Dict] = None):
    return SubtitleSkill(config)
