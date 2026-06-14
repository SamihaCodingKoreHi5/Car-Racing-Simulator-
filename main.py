import random
import json

cars = {
    "Nissan GTR R35": 330,
    "Toyota Supra MK4": 250,
    "BMW M4": 290,
    "Ford Mustang GT": 270,
    "Porsche 911 Turbo": 310,
    "Chevrolet Camaro SS": 275,
    "Dodge Challenger Hellcat": 320,
    "Mazda RX-7": 260,
    "Subaru WRX STI": 255,
    "Mitsubishi Lancer Evo X": 265,
    "Audi R8": 330,
    "Mercedes AMG GT": 315,
    "Lamborghini Huracan": 340,
    "Ferrari 488 GTB": 340,
    "McLaren 720S": 341,
    "Bugatti Chiron": 420,
    "Koenigsegg Jesko": 480,
    "Pagani Huayra": 370,
    "Aston Martin DBS": 305,
    "Tesla Model S Plaid": 322
}

# Load saved leaderboard
with open("leaderboard.json", "r") as file:
    data = json.load(file)

wins = data["wins"]
losses = data["losses"]

while True:

    print("\n" + "=" * 40)
    print("🏁 CAR RACING SIMULATOR 🏁")
    print("=" * 40)

    print("\nAvailable Cars:\n")

    for car, speed in cars.items():
        print(f"{car} - {speed} km/h")

    player_car = input("\nChoose your car: ")

    if player_car not in cars:
        print("\n❌ Invalid Car Selected!")
        continue

    opponent_car = random.choice(list(cars.keys()))

    while opponent_car == player_car:
        opponent_car = random.choice(list(cars.keys()))

    weather_conditions = ["Sunny", "Rainy", "Foggy"]
    weather = random.choice(weather_conditions)

    print("\n===== RACE INFO =====")
    print("🚗 Your Car :", player_car)
    print("🏎️ Opponent :", opponent_car)
    print("🌦️ Weather :", weather)

    player_speed = cars[player_car]
    opponent_speed = cars[opponent_car]

    if weather == "Rainy":
        player_speed -= 20
        opponent_speed -= 20

    elif weather == "Foggy":
        player_speed -= 10
        opponent_speed -= 10

    print("\n===== FINAL SPEEDS =====")
    print(f"🚗 {player_car}: {player_speed} km/h")
    print(f"🏎️ {opponent_car}: {opponent_speed} km/h")

    print("\n===== RACE RESULT =====")

    if player_speed > opponent_speed:
        print(f"🏆 {player_car} WINS!")
        wins += 1

    elif player_speed < opponent_speed:
        print(f"🏆 {opponent_car} WINS!")
        losses += 1

    else:
        print("🤝 DRAW!")

    # Save leaderboard after every race
    data = {
        "wins": wins,
        "losses": losses
    }

    with open("leaderboard.json", "w") as file:
        json.dump(data, file, indent=4)

    print("\n===== SCOREBOARD =====")
    print("🏆 Wins :", wins)
    print("❌ Losses :", losses)

    play_again = input("\nPlay Again? (yes/no): ").lower()

    if play_again != "yes":
        print("\n🚗 Thanks for playing!")
        print(f"Final Score -> Wins: {wins} | Losses: {losses}")
        break
