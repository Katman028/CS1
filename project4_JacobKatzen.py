# Starter Code
import random
import matplotlib.pyplot as plt
from pathlib import Path


class SpaceExplorer:
    def __init__(self, explorer_name):
        self.explorer_name = explorer_name
        self.planets = ["Mars", "Jupiter", "Saturn", "Neptune", "Venus"]
        self.space_objects = ["stars", "moons", "comets", "asteroids"]
        self.discoveries= []
        self.colors = ["red", "green", "blue", "yellow", "cyan", "magenta"]

    def explore_space(self):
        random_object = random.choice(self.space_objects)
        print(random_object)
        random_color = random.choice(self.colors)
        self.discoveries.append(random_object)

    def view_discoveries(self):
        if len (self.discoveries) == 0:
            print("No discoveries available")
        else:
            for discovery in self.discoveries:
                print(self.discoveries)
    def save_discoveries(self):
        file_path = Path("space_discovories.txt")
        file_path.write_text(self.explorer_name + str(self.discoveries))
        print("Discovered objects saved")


    def display_space(self):
        if len(self.discoveries) == 0:
            print("Explore space first to discover objects!")
            return

        plt.figure(figsize=(12, 8))
        ax = plt.gca()
        ax.set_facecolor("midnightblue")

        # Draw background stars first
        for i in range(60):
            x = random.randint(0, 100)
            y = random.randint(0, 100)
            plt.scatter(x, y, color="white", s=12)

        # Draw the discovered space objects
        for i in range(len(self.discoveries)):
            x = random.randint(10, 90)
            y = random.randint(15, 85)

            color = random.choice(self.colors)

            # Use much larger circles
            size = random.randint(1800, 3500)

            plt.scatter(
                x, y,
                s=size,
                color=color,
                edgecolors="white",
                linewidths=2,
                zorder=2
            )

            # Larger labels underneath each object
            plt.text(
                x, y - 12,
                self.discoveries[i],
                color="white",
                ha="center",
                fontsize=12,
                fontweight="bold",
                zorder=3
            )

        plt.title(
            self.explorer_name + "'s Space Discoveries",
            color="white",
            fontsize=20,
            fontweight="bold",
            pad=20
        )

        plt.xlim(0, 100)
        plt.ylim(0, 100)
        plt.axis("off")
        plt.tight_layout()
        plt.show()



def main():
    explorer_name = input("Enter explorer name: ")
    explorer = SpaceExplorer(explorer_name)
    print(f"welcome: {explorer.explorer_name}")

    print("1. Explore space/n2. View discoveries/n3. Display space scene/n4. Save and quit")
    user_choice = int(input("Enter your choice: "))
    while True:
        if user_choice == 1:
            explorer.explore_space()
            user_choice = int(input("Enter your choice: "))
        elif user_choice == 2:
            explorer.view_discoveries()
            user_choice = int(input("Enter your choice: "))
        elif user_choice == 3:
            user_choice = int(input("Enter your choice: "))
            explorer.display_space()
            user_choice = int(input("Enter your choice: "))

        elif user_choice == 4:
            explorer.save_discoveries()
            print("game complete")
            break

main()