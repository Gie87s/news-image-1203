#!/usr/bin/env python3
"""
verify_layout.py - Tests each of the six news cards individually by rendering them
on a test canvas and verifying that draw_card succeeds (no overflow).
Prints PASS/FAIL per card.
"""

from PIL import Image, ImageDraw
from build_image import STORIES, draw_card, CARD_W, CARD_H

def verify_all_cards():
    print("Verifying layout for all 6 cards...")
    all_pass = True

    # Test canvas dimensions matching individual card size
    test_w = int(CARD_W)
    test_h = int(CARD_H)

    for i, story in enumerate(STORIES):
        # Create a small test canvas for this card
        img = Image.new("RGB", (test_w, test_h), color="#FAF7F2")
        draw = ImageDraw.Draw(img)

        # Draw card at (0, 0, test_w, test_h)
        success = draw_card(draw, (0, 0, test_w, test_h), story)

        status = "PASS" if success else "FAIL"
        print(f"Card {i+1} [{story['tag']}] - {story['headline']}: {status}")

        if not success:
            all_pass = False

    if all_pass:
        print("\nAll cards verified successfully (PASS).")
    else:
        print("\nSome cards FAILED layout verification.")
        exit(1)

if __name__ == "__main__":
    verify_all_cards()
