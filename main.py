"""DevOps Lab 1: базовий код проєкту для роботи з Git."""

from datetime import date


def project_info() -> dict:
    return {
        "назва": "devops-lab1",
        "автор": "Валентина Мандра",
        "тема": "Налаштування Git-репозиторію та підключення до GitHub",
    }


def main() -> None:
    print("DevOps Lab 1")
    for key, value in project_info().items():
        print(f"{key}: {value}")
    print(f"дата запуску: {date.today():%d.%m.%Y}")


if __name__ == "__main__":
    main()
