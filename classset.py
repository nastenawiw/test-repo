import random

shapes   = ["diamond", "squiggle", "oval"]      
numbers  = [1, 2, 3]                            
colors   = ["green", "purple", "red"]           
shadings = ["solid", "striped", "open"]        




class Card:
    def __init__(self, shape, number, color, shading): #Setting the card properties
        self.number = number 
        self.color = color 
        self.shading = shading
        self.shape = shape
    def is_pair(self, other):

        same_shape = self.shape == other.shape
        same_color = self.color == other.color
        same_number = self.number == other.number
        same_shading = self.shading == other.shading

        same_count = sum([same_shape, same_color, same_number, same_shading]) #counting the amount of shared features

        return same_count >= 2




    def __eq__(self, other): #cheks if the objects are identical
        """
        The function __eq__ compares two Card objects based on their shape, color, number, and shading
        attributes to determine if they are identical.
        
        :param other: The `other` parameter in the `__eq__` method represents another `Card` object that
        you want to compare against the current `Card` object to check for equality based on their shape,
        color, number, and shading attributes
        :return: If the `other` object is not an instance of the `Card` class, the method returns
        `NotImplemented`.
        """
        """
        Check whether two cards are identical.

        Two cards are considered equal if they share the same
        shape, color, number, and shading values.

        Args:
            other (Card): The card to compare against.

        Returns:
            bool: True if all attributes are equal, False otherwise.
        """
        if not isinstance(other, Card):
            return NotImplemented


        return (
                self.shape == other.shape
                and self.color == other.color
                and self.number == other.number
                and self.shading == other.shading
        )

    def __repr__(self):    
        return (
            f"Card(shape='{self.shape}', "
            f"color='{self.color}', "
            f"number={self.number}, "
            f"shading='{self.shading}')"
        ) 


def create_deck(num_cards, colors, shapes, numbers, shadings):
    all_cards = [
    Card(shape, number, color, shading)
    for shape in shapes
    for number in numbers
    for color in colors
    for shading in shadings ] #creates card for every possible feature combibations 

    if num_cards > len(all_cards):
        raise ValueError("num_cards is larger than total possible card combinations.") #בדיקה האם מספר הקלפים המבוקש עומד במספר הקובינציות האפשריות 

    
    deck = random.sample(all_cards, num_cards) #creates a random deck without duplicates

    return deck



def main():
    SHAPE_LIST = ['diamond', 'squiggle', 'oval']
    NUMBER_LIST = [1, 2, 3]
    COLOR_LIST = ['green', 'purple', 'red']
    SHADING_LIST = ['solid', 'striped', 'open']



if __name__ == '__main__':
    main()
