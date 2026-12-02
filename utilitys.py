import pygame
pygame.init()
myfont_small = pygame.font.Font('8bitOperatorPlus8-Regular.ttf', 40)
myfont_big = pygame.font.Font('8bitOperatorPlus8-Regular.ttf', 100)
big_text = myfont_big.render('Surviver!', True, (255, 0, 0))
text = myfont_small.render('Press Space to START!', True, (255, 0, 0))

end_big_text= myfont_big.render('GAME OVER', True, (0, 0, 0))
end_text= myfont_small.render('Press Space to exit game', True, (0, 0, 0))
quit_text = myfont_small.render('Press ESC to Exit:(', True, (255, 0, 0))
big_text_rect = big_text.get_rect()
text_rect = text.get_rect()
end_big_text_rect= end_big_text.get_rect()
end_text_rect= end_text.get_rect()
quit_text_rect=quit_text.get_rect()
text_rect.center = (630, 403)
big_text_rect.center = (630, 363)
end_text_rect.center = (630, 443)
end_big_text_rect.center = (630, 363)
quit_text_rect.center=(630,443)
def get_end_score(kills): # takes the kills veriable from my other file so I can use it here and push it back
    end_score_text = myfont_small.render(f'You got {kills} Kills!', True, (0, 0, 0))
    end_score_text_rect = end_score_text.get_rect(center=(630, 403))
    return end_score_text, end_score_text_rect