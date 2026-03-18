from openai import OpenAI
from rich.console import Console
from rich.markdown import Markdown
from typing import Optional
from memory import MemoryManager
import config

console = Console()

class TaskPlanner:
    def __init__(self, api_key: str, memory_manager: MemoryManager):
        self.client = OpenAI(api_key=api_key,
            base_url=config.DEEPSEEK_BASE_URL)
        self.memory_manager = memory_manager
    """构建系统提示词"""
    def _get_system_prompt(self) ->str:
        memory = self.memory_manager.get_memory()
        return f"""你是一个智能任务规划助手。你需要根据用户的目标和他们的个人经验技术栈，帮助他们分解任务并制定详细的每日计划。

用户的经验和技术栈：
{memory}

请遵循以下原则：
1. 今天要完成什么功能，创建什么文件，编写哪些模块
2. 模块中有哪些函数，每个函数的功能是什么，输入输出是什么
3. 任务之间的依赖关系和执行顺序
4. 提供必要的背景信息和资源链接，帮助用户更好地理解和完成任务
5. 根据用户技术栈，可以适当拓展新技术和工具的使用，但要确保用户能够理解和使用它们。
"""
    """生成任务计划"""
    def plan_task(self, goal: str, days: int) -> Optional[str]:
        user_prompt = f"""请帮我规划一个任务：{goal}
我需要一个{days}天的详细计划，告诉我每天应该完成哪些工作。

请按以下格式输出：
# 任务规划

## 整体概述
[简要描述项目的主要阶段和整体思路]

## 每日计划
### 第1天：[主题]
- [具体任务1]
- [具体任务2]
...

### 第2天：[主题]
...

## 项目结构
[描述项目的整体架构和文件组织]

## 注意事项
- [重要提醒1]
- [重要提醒2]
...
"""
        response = self.client.chat.completions.create(
            model=config.DEEPSEEK_MODEL,
            messages=[
                {"role": "system", "content": self._get_system_prompt()},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            max_tokens=3000,
            stream=False
        )
        return response.choices[0].message.content.strip()
    def display_plan(self, plan: str) -> None:
        """以美观的格式显示计划"""
        if plan:
            console.print(Markdown(plan))
        else:
            console.print("[red]无法生成计划[/red]")
            