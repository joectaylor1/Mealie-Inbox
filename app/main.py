from app.bot import build_bot


def main():
    print("Recipe Inbox started...")
    app = build_bot()
    app.run_polling()


if __name__ == "__main__":
    main()