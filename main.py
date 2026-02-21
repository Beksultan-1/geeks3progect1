import flet as ft
import sqlite3
from datetime import datetime

def main(page: ft.Page):
    page.title = "Сортировка имен"
    page.window_width = 500
    page.window_height = 600
    

    conn = sqlite3.connect("database.db", check_same_thread=False)
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users (name TEXT, timestamp TEXT)")
    conn.commit()

    name_input = ft.TextField(label="Введите имя", width=300)
    history_column = ft.Column(scroll=ft.ScrollMode.ALWAYS, height=300)

    def load_data(sort_alphabetical=False):
        history_column.controls.clear()
        query = "SELECT timestamp, name FROM users"
        if sort_alphabetical:
            query += " ORDER BY name COLLATE NOCASE ASC"
        
        cursor.execute(query)
        rows = cursor.fetchall()
        for row in rows:
        
            history_column.controls.append(ft.Text(f"{row[0]} - Привет, {row[1]}!"))
        page.update()

    def save_data(e):
        if name_input.value:
            now = datetime.now().strftime("%Y:%m:%d - %H:%M:%S")
            cursor.execute("INSERT INTO users (name, timestamp) VALUES (?, ?)", (name_input.value, now))
            conn.commit()
            name_input.value = ""
            load_data()

    def sort_data(e):
        load_data(sort_alphabetical=True)

    
    page.add(
        ft.Column([
            ft.Row([name_input], alignment="center"),
            ft.Row([
                ft.ElevatedButton("Отправить", on_click=save_data),
                ft.ElevatedButton("Сортировать по алфавиту", on_click=sort_data)
            ], alignment="center"),
            ft.Divider(),
            ft.Text("История:", size=20, weight="bold"),
            history_column
        ], horizontal_alignment="center")
    )
    load_data()

if __name__ == "__main__":
    
    ft.app(target=main)
