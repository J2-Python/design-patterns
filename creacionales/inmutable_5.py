from typing import Optional
from helpers.colors import RESET, Color
from dataclasses import dataclass, replace


@dataclass()  # Para hacer todas las propiedades de clase Readonly
class CodeEditorState:
    # atributos privados por convención

    _content: str
    _cursor_position: int
    _unsaved_changes: bool

    def __init__(self, content: str, cursor_position: int, unsaved_changes: bool):
        self._content = content
        self._cursor_position = cursor_position
        self._unsaved_changes = unsaved_changes

    @property
    def content(self):
        return self._content

    @property
    def cursor_position(self):
        return self._cursor_position

    @property
    def unsaved_changes(self):
        return self._unsaved_changes

    # def copy_with(self,**changes)->CodeEditorState:
    #     return replace(self,**changes)

    def copy_with(
        self,
        content: Optional[str] = None,
        cursor_position: Optional[int] = None,
        unsaved_changes: Optional[bool] = None,
    ) -> "CodeEditorState":

        content = content if content is not None else self.content
        cursor_position = (
            cursor_position if cursor_position is not None else self.cursor_position
        )
        unsaved_changes = (
            unsaved_changes if unsaved_changes is not None else self.unsaved_changes
        )
        return CodeEditorState(
            content=content,
            cursor_position=cursor_position,
            unsaved_changes=unsaved_changes,
        )

    def display_state(self):
        print(
            f"""
              Estado del Editor:
              Contenido: {self.content}
              Cursor Pos : {self.cursor_position}
              Unsaved changes: {self.unsaved_changes}
              """
        )


class CodeEditorHistory:
    _history: list[CodeEditorState] = []
    _current_index: int = -1  # 0,1,2,3,4,5,6

    def save(self, state: CodeEditorState):
        if self._current_index < len(self._history) - 1:
            #! eliminamos parte del historial despues del _current_index
            self._history = self._history[0 : self._current_index + 1]

        #!insertamos en el historial
        self._history.append(state)
        self._current_index += 1

    def undo(self):
        if self._current_index > 0:
            self._current_index -= 1
            return self._history[self._current_index]
        return None

    def redo(self):
        if self._current_index < len(self._history) - 1:
            self._current_index += 1
            return self._history[self._current_index]
        return None


def main():
    history = CodeEditorHistory()
    editor_state = CodeEditorState(
        content="print(f{holamundo})", cursor_position=2, unsaved_changes=False
    )

    history.save(editor_state)

    print(f"{Color.GRAY.value}Estado Inicial{RESET}")
    editor_state.display_state()

    editor_state = editor_state.copy_with(
        content="console.log('Hola Mundo'); \nconsole.log('Nueva línea');",
        cursor_position=3,
        unsaved_changes=True,
    )
    history.save(editor_state)
    
    print(f"{Color.RED.value}Despues del primer cambio{RESET}")
    editor_state.display_state()
    
    print(f"{Color.YELLOW.value}Despues de mover el cursor{RESET}")
    editor_state=editor_state.copy_with(cursor_position=5)
    history.save(editor_state)
    editor_state.display_state()
    
    
    print(f"{Color.BLUE.value}Despues del UNDO{RESET}")
    editor_state=history.undo()
    editor_state.display_state() # type: ignore
    
    print(f"{Color.ORANGE.value}Despues del REDO{RESET}")
    editor_state=history.redo()
    editor_state.display_state() # type: ignore
    


main()
