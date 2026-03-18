## 核心模块
### memory.py
#### 类：'MemoryManager'
用来管理用户经验与技术栈。构造函数：`
__init__(self, memory_file: str)`
| 参数 | 功能描述 | 类型 | 
| --- | --- | --- |
| `memory_file` | 记忆文件的路径 | str |

方法：
| 工具名称 | 功能描述 | 输入参数 | 输出参数 |
| --- | --- | --- | --- |
| `load_memory` | 的 | 的 | 的 |
| `save_memory` | 的 | 的 | 的 |
| `get_memory` | 的 | 的 | 的 |
### planner.py
#### 类：'TaskPlanner'
用来调用llm规划任务步骤。构造函数：`
__init__(self, api_key: str, memory_manager: MemoryManager)`
| 参数 | 功能描述 | 类型 | 
| --- | --- | --- |
| `api_key` | llm的api存储在config | str |
| `memory_manager` | 记忆管理器 | MemoryManager |

方法：
| 工具名称 | 功能描述 | 输入参数 | 输出参数 |
| --- | --- | --- | --- |
| `_get_system_prompt` | 的 | 的 | 的 |
| `plan_task` | 的 | 的 | 的 |
| `display_plan` | 的 | 的 | 的 |
### main.py
#### 类：'AgentAssistant'
调用llm规划任务步骤，同时承担界面的功能。构造函数：`
__init__(self)`

方法：
| 工具名称 | 功能描述 | 输入参数 | 输出参数 |
| --- | --- | --- | --- |
| `setup_memory` | 的 | 的 | 的 |
| `plan_workflow` | 的 | 的 | 的 |
| `run` | 的 | 的 | 的 |