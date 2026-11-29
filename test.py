
from unittest import TestCase, main
from unittest.mock import Mock
import donkeykong
from donkeykong import Mario, Barrel, FireBarrel, CheckVictory, BounceGame, Platform, Ladder,Arena

donkeykong.g2d = Mock()

class MarioTest(TestCase):

    def test_right(self):
        arena=Mock()
        arena.size.return_value = (224, 256)

        platform=Mock(spec=Platform)
        platform.size.return_value=(16,8)
        platform.pos.return_value=(0,248)

        arena.current_keys.return_value = ["ArrowRight"]
        arena.collisions.return_value = [platform]
        mario = Mario((4,240))
        mario.move(arena)
        m_x,m_y=mario.pos()
        self.assertEqual(m_x,6)
    
    def test_left(self):
        arena=Mock()
        arena.size.return_value = (224, 256)

        platform=Mock(spec=Platform)
        platform.size.return_value=(16,8)
        platform.pos.return_value=(0,248)

        arena.current_keys.return_value = ["ArrowLeft"]
        arena.collisions.return_value = [platform]
        mario = Mario((4,240))
        mario.move(arena)
        m_x,m_y=mario.pos()
        self.assertEqual(m_x,2)

    def test_down(self):
        arena=Mock()
        arena.size.return_value = (224, 256)

        platform=Mock(spec=Platform)
        platform.size.return_value=(16,8)
        platform.pos.return_value=(96,182)

        ladder=Mock(spec=Ladder)
        ladder.size.return_value=(8,36)
        ladder.pos.return_value=(96,180)
        arena.current_keys.return_value = ["ArrowDown"]
        arena.collisions.return_value = [platform,ladder]
        mario = Mario((112,182-16))
        mario.move(arena)
        m_x,m_y=mario.pos()
        self.assertEqual(mario.pos(),(112,182-8))

    def test_up(self):
        arena=Mock()
        arena.size.return_value = (224, 256)

        platform=Mock(spec=Platform)
        platform.size.return_value=(16,8)
        platform.pos.return_value=(96,214)

        ladder=Mock(spec=Ladder)
        ladder.size.return_value=(8,36)
        ladder.pos.return_value=(96,180)
        arena.current_keys.return_value = ["ArrowUp"]
        arena.collisions.return_value = [platform,ladder]
        mario = Mario((112,214-16))
        mario.move(arena)
        self.assertEqual(mario.pos(),(112,214-8))

class BarrelTest(TestCase):

    def test_movement(self):
        arena=Mock()
        arena.size.return_value = (224, 256)

        platform=Mock(spec=Platform)
        platform.size.return_value=(16,8)
        platform.pos.return_value=(64,84)

        arena.collisions.return_value = [platform]
        barrel = Barrel((62,70))
        barrel.move(arena)
        b_x,b_y=barrel.pos()
        self.assertEqual(b_x,62+2)
    


class CollideTest(TestCase):

    def test_collideMario(self):

        arena=Mock()
        arena.size.return_value = (224, 256)
        mario=Mock(spec=Mario)

        mario.pos.return_value=(16,223)

        arena.collisions.return_value = [mario]
        barrel = Barrel((12,235))
        barrel.move(arena)
        self.assertTrue(arena.collisions(barrel))

    

    def test_collide_fireBarrel(self):
        arena=Mock()
        fireBarrel=Mock(spec=FireBarrel)
        arena.size.return_value = (224, 256)

        fireBarrel.size.return_value=(10,25)
        fireBarrel.pos.return_value=(16,223)

        # Simuliamo la pressione del tasto "ArrowRight"
        arena.collisions.return_value = [fireBarrel]
        barrel = Barrel((15,235))
        barrel.move(arena)
        self.assertTrue(arena.collisions(barrel))

class VictoryTest(TestCase):

    def test_victory(self):
        arena=Mock()
        arena.size.return_value = (224, 256)

        victory = Mock(spec=CheckVictory)
        
        platform = Mock(spec=Platform)
        platform.size.return_value=(16,8)
        platform.pos.return_value=(88,56)
        arena.current_keys.return_value = ["ArrowRight"]

        mario=Mario((86,56))

        arena.collisions.return_value = [victory]
        mario.move(arena)
        self.assertTrue(arena.collisions(mario))

    def test_lose(self):
        arena=Mock()
        arena.size.return_value = (224, 256)
        mario=Mock(spec=Mario)

        mario.pos.return_value=(16,223)

        arena.collisions.return_value = [mario]
        barrel = Barrel((12,235))
        barrel.move(arena)
        self.assertTrue(arena.collisions(barrel))

if __name__ == "__main__":
    main()
