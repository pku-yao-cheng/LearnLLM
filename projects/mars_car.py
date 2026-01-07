"""
火星车控制系统

需求细化：
1. 坐标系统：标准笛卡尔坐标系
   - 原点 (0, 0)
   - 北 (North): +Y 方向
   - 东 (East): +X 方向
   - 南 (South): -Y 方向
   - 西 (West): -X 方向

2. 方向系统：
   - 初始方向：朝北 (N)
   - 左转 (L): 逆时针旋转90度 (N->W->S->E->N)
   - 右转 (R): 顺时针旋转90度 (N->E->S->W->N)

3. 移动规则：
   - Move (M): 沿当前方向移动1个单位距离

4. 命令格式：
   - 单个命令：'L', 'R', 'M'
   - 批量命令：字符串如 'LMLMLMLMM'

5. 输出格式：
   - 每条命令后输出：位置 (x, y) 和方向 (N/E/S/W)

6. 多车管理：
   - create rover: 创建新的火星车
   - delete rover: 删除指定的火星车
   - select rover: 选择当前操作的火星车

7. 碰撞检测：
   - 记录每个火星车的位置
   - 移动前检查前方位置是否被其他火星车占用
   - 如果前方有车，move 命令失败

8. 命令模式设计：
   - Command 接口：定义命令执行方法
   - 具体命令类：MoveCommand, TurnLeftCommand, TurnRightCommand, CreateRoverCommand等
   - CommandParser：解析字符串命令
   - CommandExecutor：执行命令，支持撤销、日志等功能
"""

from enum import Enum
from abc import ABC, abstractmethod
from typing import Optional, Dict, Any, List


class CollisionError(Exception):
    """碰撞异常：当前方位置被其他火星车占用时抛出"""
    pass


class CommandError(Exception):
    """命令执行错误"""
    pass


class Direction(Enum):
    """方向枚举类"""
    N = ('N', (0, 1))    # 北：Y+1
    E = ('E', (1, 0))    # 东：X+1
    S = ('S', (0, -1))   # 南：Y-1
    W = ('W', (-1, 0))   # 西：X-1
    
    def __init__(self, symbol, vector):
        """初始化方向枚举值"""
        self.symbol = symbol
        self.vector = vector
    
    def __str__(self):
        """返回方向符号字符串"""
        return self.symbol
    
    @classmethod
    def from_string(cls, value):
        """从字符串创建方向枚举"""
        if isinstance(value, cls):
            return value
        value = value.upper().strip()
        for direction in cls:
            if direction.symbol == value:
                return direction
        raise ValueError(f"无效的方向: {value}。必须是 N, E, S, W 之一")
    
    def turn_left(self):
        """左转（逆时针90度）：N->W->S->E->N"""
        # 逆时针顺序
        left_rotation = [Direction.N, Direction.W, Direction.S, Direction.E]
        current_idx = left_rotation.index(self)
        return left_rotation[(current_idx + 1) % len(left_rotation)]
    
    def turn_right(self):
        """右转（顺时针90度）：N->E->S->W->N"""
        # 顺时针顺序
        right_rotation = [Direction.N, Direction.E, Direction.S, Direction.W]
        current_idx = right_rotation.index(self)
        return right_rotation[(current_idx + 1) % len(right_rotation)]


class MarsRover:
    """火星车类"""
    
    def __init__(self, x=0, y=0, direction='N'):
        """
        初始化火星车
        
        Args:
            x: 初始X坐标，默认0
            y: 初始Y坐标，默认0
            direction: 初始方向，默认'N'（北），可以是字符串或Direction枚举
        """
        self.x = x
        self.y = y
        self.direction = Direction.from_string(direction)
    
    def turn_left(self):
        """左转（逆时针90度）"""
        self.direction = self.direction.turn_left()
        return self
    
    def turn_right(self):
        """右转（顺时针90度）"""
        self.direction = self.direction.turn_right()
        return self
    
    def get_next_position(self):
        """
        获取移动后的下一个位置（不实际移动）
        
        Returns:
            tuple: (x, y) 下一个位置的坐标
        """
        dx, dy = self.direction.vector
        return (self.x + dx, self.y + dy)
    
    def move(self):
        """沿当前方向移动1个单位"""
        dx, dy = self.direction.vector
        self.x += dx
        self.y += dy
        return self
    
    def execute_command(self, command):
        """
        执行单个命令
        
        Args:
            command: 命令字符 ('L', 'R', 'M')
        
        Returns:
            self: 返回自身以支持链式调用
        """
        command = command.upper().strip()
        
        if command == 'L':
            self.turn_left()
        elif command == 'R':
            self.turn_right()
        elif command == 'M':
            self.move()
        else:
            raise ValueError(f"无效的命令: {command}。必须是 L, R, M 之一")
        
        return self
    
    def execute_commands(self, commands):
        """
        执行一系列命令
        
        Args:
            commands: 命令字符串，如 'LMLMLMLMM'
        
        Returns:
            list: 每条命令执行后的状态列表
        """
        states = []
        for cmd in commands:
            self.execute_command(cmd)
            states.append(self.get_status())
        return states
    
    def get_status(self):
        """
        获取当前状态
        
        Returns:
            dict: 包含位置和方向的状态字典
        """
        return {
            'position': (self.x, self.y),
            'direction': str(self.direction)
        }
    
    def __repr__(self):
        """字符串表示"""
        return f"MarsRover(position=({self.x}, {self.y}), direction={self.direction})"


# ==================== 命令模式实现 ====================

class Command(ABC):
    """命令接口：所有命令的基类"""
    
    @abstractmethod
    def execute(self, manager: 'RoverManager') -> Dict[str, Any]:
        """
        执行命令
        
        Args:
            manager: RoverManager实例
        
        Returns:
            dict: 命令执行结果
        """
        pass
    
    @abstractmethod
    def undo(self, manager: 'RoverManager') -> Dict[str, Any]:
        """
        撤销命令（可选功能）
        
        Args:
            manager: RoverManager实例
        
        Returns:
            dict: 撤销结果
        """
        pass
    
    def __str__(self):
        """命令的字符串表示"""
        return self.__class__.__name__


class MoveCommand(Command):
    """移动命令"""
    
    def __init__(self, rover_name: Optional[str] = None):
        """
        初始化移动命令
        
        Args:
            rover_name: 要移动的火星车名称，None表示使用当前选中的
        """
        self.rover_name = rover_name
        self._previous_position = None
        self._previous_rover_name = None
    
    def execute(self, manager: 'RoverManager') -> Dict[str, Any]:
        """执行移动命令"""
        if self.rover_name:
            rover = manager.get_rover(self.rover_name)
            actual_name = self.rover_name
        else:
            rover = manager.get_current_rover()
            actual_name = manager.current_rover_name
        
        # 保存状态用于撤销
        self._previous_position = (rover.x, rover.y)
        self._previous_rover_name = actual_name
        
        # 检查碰撞
        next_pos = rover.get_next_position()
        blocking_rover = manager._check_collision(actual_name, next_pos)
        
        if blocking_rover:
            raise CollisionError(
                f"火星车 '{actual_name}' 无法移动：前方位置 {next_pos} 已被火星车 '{blocking_rover}' 占用"
            )
        
        rover.move()
        return {
            'success': True,
            'status': rover.get_status(),
            'message': f"火星车 '{actual_name}' 移动成功"
        }
    
    def undo(self, manager: 'RoverManager') -> Dict[str, Any]:
        """撤销移动命令"""
        if self._previous_position is None:
            raise CommandError("无法撤销：命令尚未执行")
        
        rover = manager.get_rover(self._previous_rover_name)
        rover.x, rover.y = self._previous_position
        
        return {
            'success': True,
            'status': rover.get_status(),
            'message': f"已撤销火星车 '{self._previous_rover_name}' 的移动"
        }


class TurnLeftCommand(Command):
    """左转命令"""
    
    def __init__(self, rover_name: Optional[str] = None):
        """
        初始化左转命令
        
        Args:
            rover_name: 要转向的火星车名称，None表示使用当前选中的
        """
        self.rover_name = rover_name
        self._previous_direction = None
        self._previous_rover_name = None
    
    def execute(self, manager: 'RoverManager') -> Dict[str, Any]:
        """执行左转命令"""
        if self.rover_name:
            rover = manager.get_rover(self.rover_name)
            actual_name = self.rover_name
        else:
            rover = manager.get_current_rover()
            actual_name = manager.current_rover_name
        
        # 保存状态用于撤销
        self._previous_direction = rover.direction
        self._previous_rover_name = actual_name
        
        rover.turn_left()
        return {
            'success': True,
            'status': rover.get_status(),
            'message': f"火星车 '{actual_name}' 左转成功"
        }
    
    def undo(self, manager: 'RoverManager') -> Dict[str, Any]:
        """撤销左转命令（右转回去）"""
        if self._previous_direction is None:
            raise CommandError("无法撤销：命令尚未执行")
        
        rover = manager.get_rover(self._previous_rover_name)
        rover.direction = self._previous_direction
        
        return {
            'success': True,
            'status': rover.get_status(),
            'message': f"已撤销火星车 '{self._previous_rover_name}' 的左转"
        }


class TurnRightCommand(Command):
    """右转命令"""
    
    def __init__(self, rover_name: Optional[str] = None):
        """
        初始化右转命令
        
        Args:
            rover_name: 要转向的火星车名称，None表示使用当前选中的
        """
        self.rover_name = rover_name
        self._previous_direction = None
        self._previous_rover_name = None
    
    def execute(self, manager: 'RoverManager') -> Dict[str, Any]:
        """执行右转命令"""
        if self.rover_name:
            rover = manager.get_rover(self.rover_name)
            actual_name = self.rover_name
        else:
            rover = manager.get_current_rover()
            actual_name = manager.current_rover_name
        
        # 保存状态用于撤销
        self._previous_direction = rover.direction
        self._previous_rover_name = actual_name
        
        rover.turn_right()
        return {
            'success': True,
            'status': rover.get_status(),
            'message': f"火星车 '{actual_name}' 右转成功"
        }
    
    def undo(self, manager: 'RoverManager') -> Dict[str, Any]:
        """撤销右转命令（左转回去）"""
        if self._previous_direction is None:
            raise CommandError("无法撤销：命令尚未执行")
        
        rover = manager.get_rover(self._previous_rover_name)
        rover.direction = self._previous_direction
        
        return {
            'success': True,
            'status': rover.get_status(),
            'message': f"已撤销火星车 '{self._previous_rover_name}' 的右转"
        }


class CreateRoverCommand(Command):
    """创建火星车命令"""
    
    def __init__(self, name: str, x: int = 0, y: int = 0, direction: str = 'N'):
        """
        初始化创建命令
        
        Args:
            name: 火星车名称
            x: 初始X坐标
            y: 初始Y坐标
            direction: 初始方向
        """
        self.name = name
        self.x = x
        self.y = y
        self.direction = direction
        self._created = False
    
    def execute(self, manager: 'RoverManager') -> Dict[str, Any]:
        """执行创建命令"""
        rover = manager.create_rover(self.name, self.x, self.y, self.direction)
        self._created = True
        return {
            'success': True,
            'status': rover.get_status(),
            'message': f"成功创建火星车 '{self.name}'"
        }
    
    def undo(self, manager: 'RoverManager') -> Dict[str, Any]:
        """撤销创建命令（删除火星车）"""
        if not self._created:
            raise CommandError("无法撤销：命令尚未执行")
        
        manager.delete_rover(self.name)
        self._created = False
        return {
            'success': True,
            'message': f"已撤销创建火星车 '{self.name}'"
        }


class DeleteRoverCommand(Command):
    """删除火星车命令"""
    
    def __init__(self, name: str):
        """
        初始化删除命令
        
        Args:
            name: 要删除的火星车名称
        """
        self.name = name
        self._rover_data = None  # 保存被删除的火星车数据用于撤销
    
    def execute(self, manager: 'RoverManager') -> Dict[str, Any]:
        """执行删除命令"""
        rover = manager.get_rover(self.name)
        # 保存数据用于撤销
        self._rover_data = {
            'x': rover.x,
            'y': rover.y,
            'direction': str(rover.direction)
        }
        manager.delete_rover(self.name)
        return {
            'success': True,
            'message': f"成功删除火星车 '{self.name}'"
        }
    
    def undo(self, manager: 'RoverManager') -> Dict[str, Any]:
        """撤销删除命令（重新创建火星车）"""
        if self._rover_data is None:
            raise CommandError("无法撤销：命令尚未执行")
        
        rover = manager.create_rover(
            self.name,
            self._rover_data['x'],
            self._rover_data['y'],
            self._rover_data['direction']
        )
        return {
            'success': True,
            'status': rover.get_status(),
            'message': f"已撤销删除火星车 '{self.name}'"
        }


class SelectRoverCommand(Command):
    """选择火星车命令"""
    
    def __init__(self, name: str):
        """
        初始化选择命令
        
        Args:
            name: 要选择的火星车名称
        """
        self.name = name
        self._previous_name = None
    
    def execute(self, manager: 'RoverManager') -> Dict[str, Any]:
        """执行选择命令"""
        self._previous_name = manager.current_rover_name
        rover = manager.select_rover(self.name)
        return {
            'success': True,
            'status': rover.get_status(),
            'message': f"已选择火星车 '{self.name}'"
        }
    
    def undo(self, manager: 'RoverManager') -> Dict[str, Any]:
        """撤销选择命令（恢复之前的选择）"""
        if self._previous_name is None:
            raise CommandError("无法撤销：命令尚未执行")
        
        if self._previous_name:
            rover = manager.select_rover(self._previous_name)
            return {
                'success': True,
                'status': rover.get_status(),
                'message': f"已恢复选择火星车 '{self._previous_name}'"
            }
        else:
            return {
                'success': True,
                'message': "已恢复：无选中的火星车"
            }


class ListRoversCommand(Command):
    """列出所有火星车命令"""
    
    def execute(self, manager: 'RoverManager') -> Dict[str, Any]:
        """执行列出命令"""
        rovers_info = manager.list_rovers()
        return {
            'success': True,
            'rovers': rovers_info,
            'message': f"共有 {len(rovers_info)} 个火星车"
        }
    
    def undo(self, manager: 'RoverManager') -> Dict[str, Any]:
        """列出命令无需撤销"""
        return {
            'success': True,
            'message': "列出命令无需撤销"
        }


class CommandParser:
    """命令解析器：将字符串命令解析为命令对象"""
    
    @staticmethod
    def parse(command_str: str) -> Command:
        """
        解析命令字符串
        
        支持的格式：
        - "M" 或 "m" -> MoveCommand
        - "L" 或 "l" -> TurnLeftCommand
        - "R" 或 "r" -> TurnRightCommand
        - "CREATE name x y direction" -> CreateRoverCommand
        - "DELETE name" -> DeleteRoverCommand
        - "SELECT name" -> SelectRoverCommand
        - "LIST" -> ListRoversCommand
        - "name:M" -> 在指定火星车上执行移动命令
        
        Args:
            command_str: 命令字符串
        
        Returns:
            Command: 命令对象
        
        Raises:
            ValueError: 如果命令格式无效
        """
        command_str = command_str.strip()
        if not command_str:
            raise ValueError("命令不能为空")
        
        parts = command_str.split()
        cmd_type = parts[0].upper()
        
        # 检查是否是 "name:command" 格式
        if ':' in cmd_type:
            rover_name, cmd = cmd_type.split(':', 1)
            if cmd == 'M':
                return MoveCommand(rover_name=rover_name)
            elif cmd == 'L':
                return TurnLeftCommand(rover_name=rover_name)
            elif cmd == 'R':
                return TurnRightCommand(rover_name=rover_name)
            else:
                raise ValueError(f"未知的命令: {cmd}")
        
        # 单个字符命令
        if len(command_str) == 1:
            cmd = command_str.upper()
            if cmd == 'M':
                return MoveCommand()
            elif cmd == 'L':
                return TurnLeftCommand()
            elif cmd == 'R':
                return TurnRightCommand()
            else:
                raise ValueError(f"未知的命令: {cmd}")
        
        # 多词命令
        if cmd_type == 'CREATE':
            if len(parts) < 2:
                raise ValueError("CREATE 命令需要指定名称")
            name = parts[1]
            x = int(parts[2]) if len(parts) > 2 else 0
            y = int(parts[3]) if len(parts) > 3 else 0
            direction = parts[4] if len(parts) > 4 else 'N'
            return CreateRoverCommand(name, x, y, direction)
        
        elif cmd_type == 'DELETE':
            if len(parts) < 2:
                raise ValueError("DELETE 命令需要指定名称")
            return DeleteRoverCommand(parts[1])
        
        elif cmd_type == 'SELECT':
            if len(parts) < 2:
                raise ValueError("SELECT 命令需要指定名称")
            return SelectRoverCommand(parts[1])
        
        elif cmd_type == 'LIST':
            return ListRoversCommand()
        
        else:
            raise ValueError(f"未知的命令: {cmd_type}")
    
    @staticmethod
    def parse_batch(commands_str: str) -> List[Command]:
        """
        解析批量命令字符串（如 "LMLMLMLMM"）
        
        Args:
            commands_str: 命令字符串
        
        Returns:
            list[Command]: 命令对象列表
        """
        commands = []
        for cmd_char in commands_str:
            commands.append(CommandParser.parse(cmd_char))
        return commands


class CommandExecutor:
    """命令执行器：执行命令并支持撤销、日志等功能"""
    
    def __init__(self, manager: 'RoverManager'):
        """
        初始化命令执行器
        
        Args:
            manager: RoverManager实例
        """
        self.manager = manager
        self.history: List[Command] = []  # 命令历史（用于撤销）
        self.max_history = 100  # 最大历史记录数
    
    def execute(self, command: Command) -> Dict[str, Any]:
        """
        执行命令
        
        Args:
            command: 命令对象
        
        Returns:
            dict: 执行结果
        """
        try:
            result = command.execute(self.manager)
            # 记录历史（仅记录可撤销的命令）
            if not isinstance(command, ListRoversCommand):
                self.history.append(command)
                if len(self.history) > self.max_history:
                    self.history.pop(0)
            return result
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'message': f"命令执行失败: {str(e)}"
            }
    
    def execute_string(self, command_str: str) -> Dict[str, Any]:
        """
        执行字符串命令
        
        Args:
            command_str: 命令字符串
        
        Returns:
            dict: 执行结果
        """
        try:
            command = CommandParser.parse(command_str)
            return self.execute(command)
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'message': f"命令解析失败: {str(e)}"
            }
    
    def execute_batch(self, commands_str: str) -> List[Dict[str, Any]]:
        """
        执行批量命令
        
        Args:
            commands_str: 批量命令字符串（如 "LMLMLMLMM"）
        
        Returns:
            list[dict]: 执行结果列表
        """
        commands = CommandParser.parse_batch(commands_str)
        results = []
        for cmd in commands:
            result = self.execute(cmd)
            results.append(result)
        return results
    
    def undo(self) -> Optional[Dict[str, Any]]:
        """
        撤销上一个命令
        
        Returns:
            dict: 撤销结果，如果没有可撤销的命令则返回None
        """
        if not self.history:
            return {
                'success': False,
                'message': "没有可撤销的命令"
            }
        
        command = self.history.pop()
        try:
            result = command.undo(self.manager)
            return result
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'message': f"撤销失败: {str(e)}"
            }
    
    def clear_history(self):
        """清空命令历史"""
        self.history.clear()


class RoverManager:
    """火星车管理器：管理多个火星车实例"""
    
    def __init__(self):
        """初始化管理器"""
        self.rovers = {}  # 存储所有火星车：{name: MarsRover}
        self.current_rover_name = None  # 当前选中的火星车名称
    
    def _get_position_map(self):
        """
        获取所有火星车的位置映射
        
        Returns:
            dict: {位置(x, y): 火星车名称} 的映射
        """
        position_map = {}
        for name, rover in self.rovers.items():
            pos = (rover.x, rover.y)
            position_map[pos] = name
        return position_map
    
    def _check_collision(self, rover_name, target_position):
        """
        检查目标位置是否会发生碰撞
        
        Args:
            rover_name: 要移动的火星车名称
            target_position: 目标位置 (x, y)
        
        Returns:
            str or None: 如果发生碰撞，返回占用该位置的火星车名称；否则返回None
        """
        position_map = self._get_position_map()
        blocking_rover = position_map.get(target_position)
        
        # 如果目标位置被其他火星车占用，返回占用者的名称
        if blocking_rover and blocking_rover != rover_name:
            return blocking_rover
        
        return None
    
    def create_rover(self, name, x=0, y=0, direction='N'):
        """
        创建新的火星车
        
        Args:
            name: 火星车名称（唯一标识）
            x: 初始X坐标，默认0
            y: 初始Y坐标，默认0
            direction: 初始方向，默认'N'（北）
        
        Returns:
            MarsRover: 创建的火星车实例
        
        Raises:
            ValueError: 如果名称已存在或初始位置冲突
        """
        if name in self.rovers:
            raise ValueError(f"火星车 '{name}' 已存在")
        
        # 检查初始位置是否被其他火星车占用
        position_map = self._get_position_map()
        initial_pos = (x, y)
        if initial_pos in position_map:
            blocking_rover = position_map[initial_pos]
            raise ValueError(f"初始位置 ({x}, {y}) 已被火星车 '{blocking_rover}' 占用")
        
        rover = MarsRover(x, y, direction)
        self.rovers[name] = rover
        
        # 如果没有当前选中的火星车，自动选中新创建的
        if self.current_rover_name is None:
            self.current_rover_name = name
        
        return rover
    
    def delete_rover(self, name):
        """
        删除指定的火星车
        
        Args:
            name: 要删除的火星车名称
        
        Raises:
            ValueError: 如果火星车不存在
        """
        if name not in self.rovers:
            raise ValueError(f"火星车 '{name}' 不存在")
        
        del self.rovers[name]
        
        # 如果删除的是当前选中的火星车，需要重新选择
        if self.current_rover_name == name:
            if self.rovers:
                # 选择第一个可用的火星车
                self.current_rover_name = next(iter(self.rovers))
            else:
                self.current_rover_name = None
    
    def select_rover(self, name):
        """
        选择当前操作的火星车
        
        Args:
            name: 要选择的火星车名称
        
        Returns:
            MarsRover: 选中的火星车实例
        
        Raises:
            ValueError: 如果火星车不存在
        """
        if name not in self.rovers:
            raise ValueError(f"火星车 '{name}' 不存在")
        
        self.current_rover_name = name
        return self.rovers[name]
    
    def get_current_rover(self):
        """
        获取当前选中的火星车
        
        Returns:
            MarsRover: 当前选中的火星车实例
        
        Raises:
            ValueError: 如果没有选中的火星车
        """
        if self.current_rover_name is None:
            raise ValueError("没有选中的火星车。请先创建或选择一个火星车")
        
        return self.rovers[self.current_rover_name]
    
    def get_rover(self, name):
        """
        根据名称获取火星车
        
        Args:
            name: 火星车名称
        
        Returns:
            MarsRover: 火星车实例
        
        Raises:
            ValueError: 如果火星车不存在
        """
        if name not in self.rovers:
            raise ValueError(f"火星车 '{name}' 不存在")
        
        return self.rovers[name]
    
    def list_rovers(self):
        """
        列出所有火星车
        
        Returns:
            dict: 所有火星车的名称和状态
        """
        result = {}
        for name, rover in self.rovers.items():
            result[name] = {
                'status': rover.get_status(),
                'is_current': name == self.current_rover_name
            }
        return result
    
    def get_all_positions(self):
        """
        获取所有火星车的位置记录
        
        Returns:
            dict: {位置(x, y): 火星车名称} 的映射
        """
        return self._get_position_map()
    
    def execute_command(self, command, rover_name=None):
        """
        执行命令（在当前选中的火星车上，或指定的火星车上）
        
        Args:
            command: 命令字符 ('L', 'R', 'M')
            rover_name: 可选，指定要操作的火星车名称。如果为None，使用当前选中的
        
        Returns:
            dict: 执行后的状态
        
        Raises:
            CollisionError: 如果移动命令导致碰撞
        """
        if rover_name:
            rover = self.get_rover(rover_name)
            actual_name = rover_name
        else:
            rover = self.get_current_rover()
            actual_name = self.current_rover_name
        
        command = command.upper().strip()
        
        # 如果是移动命令，先检查碰撞
        if command == 'M':
            next_pos = rover.get_next_position()
            blocking_rover = self._check_collision(actual_name, next_pos)
            
            if blocking_rover:
                raise CollisionError(
                    f"火星车 '{actual_name}' 无法移动：前方位置 {next_pos} 已被火星车 '{blocking_rover}' 占用"
                )
        
        rover.execute_command(command)
        return rover.get_status()
    
    def execute_commands(self, commands, rover_name=None):
        """
        执行一系列命令
        
        Args:
            commands: 命令字符串，如 'LMLMLMLMM'
            rover_name: 可选，指定要操作的火星车名称。如果为None，使用当前选中的
        
        Returns:
            list: 每条命令执行后的状态列表
        
        Raises:
            CollisionError: 如果某个移动命令导致碰撞
        """
        states = []
        for cmd in commands:
            state = self.execute_command(cmd, rover_name)
            states.append(state)
        return states
    
    def __repr__(self):
        """字符串表示"""
        current = f" (当前: {self.current_rover_name})" if self.current_rover_name else ""
        return f"RoverManager(rovers={len(self.rovers)}{current})"
    
    def get_executor(self) -> 'CommandExecutor':
        """
        获取命令执行器（命令模式接口）
        
        Returns:
            CommandExecutor: 命令执行器实例
        """
        return CommandExecutor(self)


def print_status(rover, command=None):
    """打印火星车状态"""
    status = rover.get_status()
    x, y = status['position']
    direction = status['direction']
    
    if command:
        print(f"执行命令: {command}")
    print(f"  位置: ({x}, {y}), 方向: {direction}")
    print()


def main():
    """主函数：演示火星车控制"""
    print("=" * 60)
    print("火星车控制系统")
    print("=" * 60)
    print()
    
    # ========== 示例1：单火星车操作 ==========
    print("示例1：单火星车操作")
    print("-" * 60)
    
    rover = MarsRover(0, 0, 'N')
    print("初始状态:")
    print_status(rover)
    
    commands = ['L', 'R', 'M', 'M', 'R', 'M']
    for cmd in commands:
        rover.execute_command(cmd)
        print_status(rover, cmd)
    
    # ========== 示例2：多火星车管理 ==========
    print("\n" + "=" * 60)
    print("示例2：多火星车管理")
    print("-" * 60)
    
    manager = RoverManager()
    
    # 创建多个火星车
    print("创建火星车...")
    manager.create_rover("Rover1", x=0, y=0, direction='N')
    manager.create_rover("Rover2", x=5, y=5, direction='E')
    manager.create_rover("Rover3", x=-3, y=2, direction='S')
    
    print(f"当前选中的火星车: {manager.current_rover_name}")
    print()
    
    # 列出所有火星车
    print("所有火星车状态:")
    rovers_info = manager.list_rovers()
    for name, info in rovers_info.items():
        status = info['status']
        current_mark = " [当前选中]" if info['is_current'] else ""
        print(f"  {name}{current_mark}: 位置 {status['position']}, 方向 {status['direction']}")
    print()
    
    # 操作当前选中的火星车（Rover1）
    print("操作当前选中的火星车 (Rover1):")
    manager.execute_command('M')
    manager.execute_command('R')
    manager.execute_command('M')
    current = manager.get_current_rover()
    print_status(current, "执行 M->R->M")
    
    # 切换到另一个火星车
    print("切换到 Rover2:")
    manager.select_rover("Rover2")
    print(f"当前选中的火星车: {manager.current_rover_name}")
    manager.execute_command('L')
    manager.execute_command('M')
    current = manager.get_current_rover()
    print_status(current, "执行 L->M")
    
    # 在指定火星车上执行命令（不切换当前选中）
    print("在 Rover3 上执行命令（不切换当前选中）:")
    manager.execute_command('M', rover_name="Rover3")
    manager.execute_command('R', rover_name="Rover3")
    rover3 = manager.get_rover("Rover3")
    print_status(rover3, "Rover3 执行 M->R")
    print(f"当前选中的火星车仍然是: {manager.current_rover_name}")
    print()
    
    # 列出所有火星车的最终状态
    print("所有火星车的最终状态:")
    rovers_info = manager.list_rovers()
    for name, info in rovers_info.items():
        status = info['status']
        current_mark = " [当前选中]" if info['is_current'] else ""
        print(f"  {name}{current_mark}: 位置 {status['position']}, 方向 {status['direction']}")
    print()
    
    # 删除一个火星车
    print("删除 Rover2:")
    manager.delete_rover("Rover2")
    print(f"当前选中的火星车: {manager.current_rover_name}")
    print("剩余火星车:")
    rovers_info = manager.list_rovers()
    for name, info in rovers_info.items():
        status = info['status']
        current_mark = " [当前选中]" if info['is_current'] else ""
        print(f"  {name}{current_mark}: 位置 {status['position']}, 方向 {status['direction']}")
    print()
    
    # ========== 示例3：批量命令 ==========
    print("=" * 60)
    print("示例3：批量命令执行")
    print("-" * 60)
    
    # 重置并创建新火星车
    manager = RoverManager()
    manager.create_rover("Explorer", x=0, y=0, direction='N')
    
    batch_commands = "LMLMLMLMM"
    print(f"执行批量命令: {batch_commands}")
    print()
    
    states = manager.execute_commands(batch_commands)
    for i, state in enumerate(states):
        x, y = state['position']
        direction = state['direction']
        print(f"步骤 {i+1}: 位置 ({x}, {y}), 方向 {direction}")
    
    print()
    print("最终状态:")
    current = manager.get_current_rover()
    print_status(current)
    
    # ========== 示例4：碰撞检测 ==========
    print("=" * 60)
    print("示例4：碰撞检测")
    print("-" * 60)
    
    manager = RoverManager()
    
    # 创建两个相邻的火星车
    print("创建两个相邻的火星车:")
    manager.create_rover("RoverA", x=0, y=0, direction='N')
    manager.create_rover("RoverB", x=0, y=1, direction='S')  # 在RoverA的正前方
    
    rovers_info = manager.list_rovers()
    for name, info in rovers_info.items():
        status = info['status']
        current_mark = " [当前选中]" if info['is_current'] else ""
        print(f"  {name}{current_mark}: 位置 {status['position']}, 方向 {status['direction']}")
    print()
    
    # 尝试让RoverA向前移动（会碰撞）
    print("尝试让 RoverA 向前移动（前方有 RoverB）:")
    manager.select_rover("RoverA")
    try:
        manager.execute_command('M')
        print("  移动成功")
    except CollisionError as e:
        print(f"  碰撞检测: {e}")
    
    print_status(manager.get_current_rover())
    
    # 让RoverB移动离开
    print("让 RoverB 移动离开:")
    manager.select_rover("RoverB")
    manager.execute_command('M')  # 向南移动，离开RoverA前方
    print_status(manager.get_current_rover(), "RoverB 执行 M")
    
    # 现在RoverA可以移动了
    print("现在 RoverA 可以向前移动了:")
    manager.select_rover("RoverA")
    manager.execute_command('M')
    print_status(manager.get_current_rover(), "RoverA 执行 M")
    
    # 演示多个火星车的碰撞检测
    print("\n演示多个火星车的碰撞检测:")
    manager = RoverManager()
    manager.create_rover("Car1", x=1, y=1, direction='E')
    manager.create_rover("Car2", x=2, y=1, direction='W')
    manager.create_rover("Car3", x=3, y=1, direction='W')
    
    print("创建三个火星车:")
    rovers_info = manager.list_rovers()
    for name, info in rovers_info.items():
        status = info['status']
        print(f"  {name}: 位置 {status['position']}, 方向 {status['direction']}")
    print()
    
    # Car1尝试向东移动，会被Car2阻挡
    print("Car1 尝试向东移动（会被 Car2 阻挡）:")
    try:
        manager.execute_command('M', rover_name="Car1")
    except CollisionError as e:
        print(f"  {e}")
    
    # Car2尝试向西移动，会被Car1阻挡
    print("\nCar2 尝试向西移动（会被 Car1 阻挡）:")
    try:
        manager.execute_command('M', rover_name="Car2")
    except CollisionError as e:
        print(f"  {e}")
    
    # Car3可以移动（前方没有车）
    print("\nCar3 尝试向西移动（前方没有车，可以移动）:")
    manager.execute_command('M', rover_name="Car3")
    car3 = manager.get_rover("Car3")
    print_status(car3, "Car3 执行 M")
    
    print("\n最终所有火星车状态:")
    rovers_info = manager.list_rovers()
    for name, info in rovers_info.items():
        status = info['status']
        print(f"  {name}: 位置 {status['position']}, 方向 {status['direction']}")
    
    # ========== 示例5：命令模式 ==========
    print("\n" + "=" * 60)
    print("示例5：命令模式（Command Pattern）")
    print("-" * 60)
    
    manager = RoverManager()
    executor = manager.get_executor()
    
    # 使用命令模式创建和管理火星车
    print("1. 使用命令模式创建火星车:")
    result = executor.execute_string("CREATE Rover1 0 0 N")
    print(f"   {result['message']}")
    
    result = executor.execute_string("CREATE Rover2 5 5 E")
    print(f"   {result['message']}")
    
    result = executor.execute_string("LIST")
    print(f"   {result['message']}")
    for name, info in result['rovers'].items():
        status = info['status']
        current_mark = " [当前选中]" if info['is_current'] else ""
        print(f"     {name}{current_mark}: 位置 {status['position']}, 方向 {status['direction']}")
    print()
    
    # 使用命令对象
    print("2. 使用命令对象执行操作:")
    move_cmd = MoveCommand()
    result = executor.execute(move_cmd)
    print(f"   {result['message']}")
    print(f"   位置: {result['status']['position']}, 方向: {result['status']['direction']}")
    
    turn_left_cmd = TurnLeftCommand()
    result = executor.execute(turn_left_cmd)
    print(f"   {result['message']}")
    print(f"   位置: {result['status']['position']}, 方向: {result['status']['direction']}")
    print()
    
    # 批量命令
    print("3. 批量命令执行:")
    results = executor.execute_batch("MRM")
    for i, result in enumerate(results):
        if result['success']:
            print(f"   步骤 {i+1}: {result['message']}")
            print(f"     位置: {result['status']['position']}, 方向: {result['status']['direction']}")
    print()
    
    # 指定火星车执行命令
    print("4. 在指定火星车上执行命令:")
    result = executor.execute_string("SELECT Rover2")
    print(f"   {result['message']}")
    
    result = executor.execute_string("Rover2:L")
    print(f"   Rover2 左转: {result['message']}")
    print(f"   位置: {result['status']['position']}, 方向: {result['status']['direction']}")
    print()
    
    # 撤销功能
    print("5. 命令撤销功能:")
    print("   当前状态:")
    current = manager.get_current_rover()
    print_status(current)
    
    print("   执行移动命令:")
    result = executor.execute_string("M")
    print(f"   {result['message']}")
    print_status(manager.get_current_rover())
    
    print("   撤销上一个命令:")
    undo_result = executor.undo()
    print(f"   {undo_result['message']}")
    print_status(manager.get_current_rover())
    
    # 碰撞检测（命令模式）
    print("6. 碰撞检测（命令模式）:")
    executor.execute_string("CREATE Rover3 0 1 N")  # 在Rover1前方
    print("   创建 Rover3 在 Rover1 前方")
    
    executor.execute_string("SELECT Rover1")
    print("   尝试让 Rover1 向前移动:")
    result = executor.execute_string("M")
    if not result['success']:
        print(f"   {result['message']}")
    print()


if __name__ == "__main__":
    main()

