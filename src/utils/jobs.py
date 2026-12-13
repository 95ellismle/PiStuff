from time import sleep
import logging

logger = logging.getLogger(__name__)


def both_blinds_freeze(config):
    logger.info('left freeze')
    config['pins']['freeze_left'].set_for_time()
    logger.info('right freeze')
    config['pins']['freeze_right'].set_for_time()


def both_blinds_down(config):
    logger.info('left down')
    config['pins']['down_left'].set_for_time()
    logger.info('right down')
    breakpoint()
    config['pins']['down_right'].set_for_time()


def both_blinds_up(config):
    logger.info('left up')
    config['pins']['up_left'].set_for_time()
    logger.info('right up')
    config['pins']['up_right'].set_for_time()
