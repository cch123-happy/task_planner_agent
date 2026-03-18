import os
from typing import List

class MemoryManager:
    def __init__(self, memory_file: str):
        self.memory_file = memory_file
        self.memory_content =  ''
        self.load_memory()
    """加载用户记忆"""
    def load_memory(self): 
        if os.path.exists(self.memory_file):
            with open(self.memory_file, 'r', encoding='utf-8') as f:
                self.memory_content = f.read()
        else:
            self.memory_content = ''
    """保存用户记忆"""
    def save_memory(self, new_memory: str):
        self.memory_content += new_memory + '\n'
        with open(self.memory_file, 'w', encoding='utf-8') as f:
            f.write(self.memory_content)
    """获取当前用户记忆"""
    def get_memory(self) -> str:
        if not self.memory_content:
            return 'No memory found.'
        return self.memory_content
    