# Quickstart: Phase I – In-Memory Console Todo App

**Feature**: 001-in-memory-todo
**Date**: 2026-01-02

## Setup

1. Ensure Python 3.13+ is installed on your system
2. Install UV package manager if not already installed:
   ```bash
   pip install uv
   ```
3. Navigate to the project directory

## Running the Application

1. Run the application:
   ```bash
   python src/cli/main.py
   ```

2. The application will present a menu with options to:
   - Add a new todo
   - View all todos
   - Update a todo
   - Delete a todo
   - Mark a todo as complete

## Basic Usage

- Select options from the menu by entering the corresponding number
- When prompted for a task ID, enter the numeric ID shown in the task list
- When entering task descriptions, avoid leading/trailing whitespace

## Example Workflow

1. Start the application
2. Choose "Add new todo" and enter a task description
3. Choose "View all todos" to see your task list
4. Choose "Mark todo as complete" and enter the ID of the task you completed
5. Exit the application when finished

## Dependencies

- Python 3.13+
- UV package manager
- Python standard library only (no external dependencies)