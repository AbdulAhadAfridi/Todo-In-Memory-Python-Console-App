# CLI Contract: Phase I – In-Memory Console Todo App

**Feature**: 001-in-memory-todo
**Date**: 2026-01-02

## Command Interface

### Main Menu Options

The application presents a menu with the following numbered options:

1. **Add Todo** - Add a new todo item
   - Input: User enters task description when prompted
   - Output: Task added with auto-generated ID, confirmation message displayed

2. **View Todos** - Display all todo items
   - Input: None required
   - Output: List of all tasks with ID, title, and completion status

3. **Update Todo** - Modify an existing todo item
   - Input: User enters task ID and new description
   - Output: Task updated, confirmation message displayed

4. **Delete Todo** - Remove a todo item
   - Input: User enters task ID to delete
   - Output: Task removed, confirmation message displayed

5. **Mark Complete** - Mark a todo as completed
   - Input: User enters task ID to mark as complete
   - Output: Task status updated to completed, confirmation message displayed

6. **Exit** - Quit the application
   - Input: None required
   - Output: Application terminates gracefully

### Input Validation

- Task IDs must be valid integers that exist in the current task list
- Task descriptions must not be empty or whitespace-only
- Menu selections must be valid numbers (1-6)

### Error Handling

- Invalid task IDs display an error message and return to menu
- Empty task descriptions display an error message and return to menu
- Invalid menu selections display an error message and show menu again

### Data Format

- Tasks are displayed in the format: `[ID] Title - [Completed/Not Completed]`
- Completed tasks show as: `[ID] Title - ✓`
- Pending tasks show as: `[ID] Title - ○`

### Session Scope

- All data exists only in memory during the application session
- Data is not persisted when the application exits
- Task IDs are sequential integers starting from 1