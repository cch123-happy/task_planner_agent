import sys
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from rich import print as rprint
from memory import MemoryManager
from planner import TaskPlanner
import config
import os
import datetime

console = Console()

class AgentAssistant:
    def __init__(self):
        if not config.DEEPSEEK_API_KEY:
            console.print("[red]错误：未找到DeepSeek API Key。请在.env文件中设置DEEPSEEK_API_KEY[/red]")
            sys.exit(1)
        
        self.memory_manager = MemoryManager(config.MEMORY_FILE)
        self.planner = TaskPlanner(config.DEEPSEEK_API_KEY, self.memory_manager)
        self.result_folder = "result"
        if not os.path.exists(self.result_folder):
            os.makedirs(self.result_folder)
            console.print(f"[dim]创建文件夹: {self.result_folder}/[/dim]")
        
    def save_plan_to_file(self, plan: str, goal: str) -> str:
        """保存计划到result文件夹"""
        # 生成文件名：使用目标的前20个字符 + 时间戳
        safe_goal = "".join(c for c in goal if c.isalnum() or c in (' ', '-', '_')).strip()
        safe_goal = safe_goal[:20]
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{safe_goal}_{timestamp}.md"
        
        filepath = os.path.join(self.result_folder, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(plan)
        
        return filepath
    
    def setup_memory(self):
        """初始设置用户记忆"""
        console.print(Panel.fit("欢迎使用智能助手！让我们先了解你的经验和技术栈", style="bold blue"))
        
        if self.memory_manager.get_memory() != "暂无用户经验和技术栈信息。":
            rprint("\n[cyan]当前已有记忆：[/cyan]")
            console.print(self.memory_manager.get_memory())
            if not Confirm.ask("是否要更新你的经验和技术栈？"):
                return
        
        rprint("\n[green]请输入你的经验和技术栈信息（例如：掌握的编程语言、框架、工具、项目经验等）：[/green]")
        rprint("[yellow]（输入完成后，请输入空行结束）[/yellow]")
        
        lines = []
        while True:
            line = input()
            if line.strip() == "":
                break
            lines.append(line)
        
        if lines:
            memory_content = "\n".join(lines)
            self.memory_manager.save_memory(memory_content)
            rprint("[green]记忆已保存！[/green]")
    
    def plan_workflow(self):
        """任务规划工作流"""
        console.print(Panel.fit("任务规划助手", style="bold magenta"))
        
        # 显示当前记忆
        rprint("\n[cyan]当前用户画像：[/cyan]")
        console.print(self.memory_manager.get_memory())
        
        # 获取用户目标
        goal = Prompt.ask("\n[bold green]请输入你的目标[/bold green]")
        
        # 获取计划天数
        days_str = Prompt.ask("计划用几天完成？", default="7")
        try:
            days = int(days_str)
        except ValueError:
            rprint("[yellow]输入无效，使用默认7天[/yellow]")
            days = 7
        
        # 生成计划
        rprint("\n[yellow]正在为你生成个性化任务计划...[/yellow]")
        plan = self.planner.plan_task(goal, days)
        rprint("\n[bold green]✨ 你的专属任务计划 ✨[/bold green]")
        if plan:
            # 保存到文件
            filepath = self.save_plan_to_file(plan, goal)
            rprint(f"[green]✓ 计划已保存到: {filepath}[/green]")
            
            # 显示计划
            rprint("\n[bold green]✨ 你的专属任务计划 ✨[/bold green]")
            self.planner.display_plan(plan)
            
            # 询问是否需要补充记忆
            if Confirm.ask("\n是否要补充新的经验信息到记忆库？"):
                new_info = Prompt.ask("请输入要补充的信息")
                if new_info:
                    self.memory_manager.update_memory(new_info)
                    rprint("[green]记忆已更新！[/green]")
        else:
            rprint("[red]计划生成失败，请重试[/red]")
    
    def run(self):
        """主运行循环"""
        while True:
            console.print("\n" + "="*50)
            rprint("[bold cyan]请选择功能：[/bold cyan]")
            rprint("1. 设置/更新经验技术栈")
            rprint("2. 任务规划")
            rprint("3. 退出")
            
            choice = Prompt.ask("请输入选项", choices=["1", "2", "3"])
            
            if choice == "1":
                self.setup_memory()
            elif choice == "2":
                if self.memory_manager.get_memory() == "暂无用户经验和技术栈信息。":
                    rprint("[yellow]提示：建议先设置你的经验技术栈，这样规划会更精准[/yellow]")
                self.plan_workflow()
            else:
                rprint("[cyan]感谢使用，再见！[/cyan]")
                break

def main():
    assistant = AgentAssistant()
    assistant.run()

if __name__ == "__main__":
    main()