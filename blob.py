import pygame
import random
import math
class Blob():
    def __init__(self, x, y, speed, vision, metabolism):
        self.x = x
        self.y = y
        self.speed = speed
        self.vision = vision
        self.metabolism = metabolism
        self.foodEaten = 0 # self.energy was ommitted as it is much more efficient to calculate per food eaten rather than continuously updating an energy value, so I swapped it out for self.foodEaten
        self.radius = 10
        self.direction = random.uniform(0, 2 * math.pi)

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            (0,200,100),
            (int(self.x), int(self.y)),
            10
        )

    def move(self):
        effective_speed = self.speed * (0.5 + self.metabolism * 0.25) # Allows for metabolism constant to influence speed

        self.x += math.cos(self.direction) * effective_speed 
        self.y += math.sin(self.direction) * effective_speed

    def check_boundaries(self, width, height):
        if self.x <= self.radius or self.x >= width - self.radius:
            self.direction = math.pi - self.direction

        if self.y <= self.radius or self.y >= height - self.radius:
            self.direction = -self.direction

        self.x = max(self.radius, min(width - self.radius, self.x))
        self.y = max(self.radius, min(height - self.radius, self.y))

    def distanceToFood(self, food):
        distance = math.sqrt((self.x - food.x)**2 + (self.y - food.y)**2)
        return distance

    def collision(self, food):
         return self.distanceToFood(food) <= self.radius + food.radius

    def nearestFoodCalculate(self, foodList):
        nearestFood = None
        nearestDistance = self.vision
        for food in foodList:
            if not food.isEaten:
                distance = self.distanceToFood(food)

                if distance < nearestDistance:
                    nearestDistance = distance
                    nearestFood = food
        return nearestFood

    def moveTowardsFood(self, nearestFood):
        self.direction = math.atan2((nearestFood.y - self.y), (nearestFood.x - self.x))

    def foodRequired(self):
        return math.ceil(self.metabolism + (0.5 * self.speed) + (0.01 * self.vision))

    def canSurvive(self):
        if self.foodEaten >= self.foodRequired():
            return True
        else:
            return False

    def canReproduce(self):
        if self.foodEaten >= (self.foodRequired() + 1):
            return True
        else:
            return False

    def reproduce(self):
        offspring = Blob(self.x, self.y, self.speed, self.vision, self.metabolism)
        offspring.mutate()
        return offspring

    def mutate(self):
        if random.random() < 0.02:
            self.speed = random.choice([self.speed - 0.2, self.speed + 0.2])
            self.speed = max(0.5, min(5, self.speed))

        if random.random() < 0.02:
            self.vision = random.choice([self.vision - 5, self.vision + 5])
            self.vision = max(10, min(200, self.vision))

        if random.random() < 0.02:
            self.metabolism = random.choice([self.metabolism - 1, self.metabolism + 1])
            self.metabolism = max(1, min(5, self.metabolism))
