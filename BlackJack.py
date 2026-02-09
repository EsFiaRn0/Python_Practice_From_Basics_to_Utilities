#   Black jack game implementation in Python
#   1 2 3 4 5 6 7 8 9 10 J Q K A
#   J Q K are worth 10 points
#   A is worth 1 or 11 points
#   The goal is to get as close to 21 points as possible without going over
#   If the player goes over 21 points, they lose
#   If the dealer goes over 21 points, the player wins
#   If the player and dealer have the same points, it's a tie
#  The player can choose to "hit" (get another card) or "stand" (keep their current hand)

import random
import sys
import time
from typing import List
from collections import namedtuple

Card = namedtuple('Card', ['rank', 'suit'])

SUITS = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
RANKS = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']

VALUES = {'2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9,
          '10': 10, 'J': 10, 'Q': 10, 'K': 10, 'A': 11}

def create_deck() -> List[Card]:
    """Create a standard deck of 52 cards."""
    return [Card(rank, suit) for suit in SUITS for rank in RANKS]

def calculate_hand_value(hand: List[Card]) -> int:
    """Calculate the total value of a hand of cards."""
    value = sum(VALUES[card.rank] for card in hand)
    aces = sum(1 for card in hand if card.rank == 'A')
    while value > 21 and aces:
        value -= 10
        aces -= 1
    return value

def display_hand(hand: List[Card], owner: str) -> None:
    """Display the cards in a hand."""
    hand_str = ', '.join(f'{card.rank} of {card.suit}' for card in hand)
    print(f"{owner}'s hand: {hand_str} (Value: {calculate_hand_value(hand)})")
    print()

def main():
    print("Welcome to Blackjack!")
    deck = create_deck()
    random.shuffle(deck)

    player_hand = [deck.pop(), deck.pop()]
    dealer_hand = [deck.pop(), deck.pop()]

    display_hand(player_hand, "Player")
    print(f"Dealer's visible card: {dealer_hand[0].rank} of {dealer_hand[0].suit}\n")

    while True:
        action = input("Do you want to 'hit' or 'stand'? ").strip().lower()

        if action == 'hit':
            player_hand.append(deck.pop())
            display_hand(player_hand, "Player")
            if calculate_hand_value(player_hand) > 21:
                print("You bust! Dealer wins.")
                print("Dealer reveals hidden card:")
                display_hand(dealer_hand, "Dealer")
                return

        elif action == 'stand':
            break

        else:
            print("Invalid input. Please enter 'hit' or 'stand'.")

    print("Dealer's turn...")
    display_hand(dealer_hand, "Dealer")
    while calculate_hand_value(dealer_hand) < 17:
        time.sleep(1)
        dealer_hand.append(deck.pop())
        display_hand(dealer_hand, "Dealer")

    player_value = calculate_hand_value(player_hand)
    dealer_value = calculate_hand_value(dealer_hand)

    if dealer_value > 21:
        print("Dealer busts! You win!")
    elif player_value > dealer_value:
        print("You win!")
    elif player_value < dealer_value:
        print("Dealer wins!")
    else:
        print("It's a tie!")

if __name__ == "__main__":
    main()

