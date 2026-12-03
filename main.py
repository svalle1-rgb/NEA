from blob import Blob
from food import Food
import pygame
import random

pygame.init()

screen = pygame.display.set_mode((900, 600))
pygame.display.set_caption("Natural Selection Simulator")

clock = pygame.time.Clock()

blobs = []

for i in range(10):
    blob = Blob(
        random.randint(10, 890),
        random.randint(10, 590),
        random.uniform(1, 3),
        random.randint(30, 100),
        random.randint(1, 5)
    )

    blobs.append(blob)

def generateFood(amount):
    foodList = []
    for i in range(amount):
        food = Food(
                random.randint(10, 890),
                random.randint(10, 590),
            )
        foodList.append(food)
    return foodList

foodList = generateFood(100)

day = 1
dayLength = 30000
dayStart = pygame.time.get_ticks()

running = True

def endDay(blobs):
    survivors = []
    for blob in blobs:
        if blob.canSurvive():
            survivors.append(blob)
            if blob.canReproduce():
                offspring = blob.reproduce()
                survivors.append(offspring)
        blob.foodEaten = 0

    return survivors



while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((30, 30, 30))

    for blob in blobs:
        nearestFood = blob.nearestFoodCalculate(foodList)
        if nearestFood is not None:
            blob.moveTowardsFood(nearestFood)
        blob.move()
        blob.check_boundaries(900, 600)
        for food in foodList:
            if not food.isEaten:
                if blob.collision(food):
                    food.isEaten = True
                    blob.foodEaten += 1

        blob.draw(screen)

    for food in foodList:
        if not food.isEaten:
            food.draw(screen)

    pygame.display.flip()
    clock.tick(60)
    currentTime = pygame.time.get_ticks()
    if currentTime - dayStart >= dayLength:
        day += 1
        dayStart = currentTime
        blobs = endDay(blobs)
        foodList = generateFood(100)
        print(f"Day number {day} has started")
        print(f"Population: {len(blobs)}")

pygame.quit()
