import numpy as np
import logging
# TODO возможно стоит перенести все дополнительные расчёты в основной скрипт
# использовать класс вместо словаря
class CoordTemplates:
    def __init__(self, detail_params):
        self.detail_params = detail_params
        self.current_edge = 0
    
    #100 right s20 t53
    #100 left s20 t29
    
    #000 right s16 t13
    #000 left s16 t37
    
    # шаблоны для шва 
    # (x,y,z), (c,b,a), S, T
    @property
    def weld_template_left(self):
        h = self.detail_params['h']
        return {
        'via': (np.array([0, -60, h+150]), np.array([-160.3, 41.3, 118.5]), 20, 31),
        'near': (np.array([0, -60, 60]), np.array([-160.3, 41.3, 118.5]), 20, 31),
        'weld': (np.array([0, 0, 0]), np.array([-160, 41, 118]), 20, 31),
        'weld2': (np.array([0, 0, 0]), np.array([-160, 41, 108]), 20, 31),
        }
    
    @property
    def weld_template_right(self):
        h = self.detail_params['h']
        return {
        'via': (np.array([0, 60, h+150]), np.array([160.3, 41.3, -118.5]), 20, 23),
        'near': (np.array([0, 60, 60]), np.array([160.3, 41.3, -118.5]), 20, 23),
        #'weld': (np.array([0, 0, 0]), np.array([160.3, 41.3, -118.5]), 20, 31),
        'weld': (np.array([0, 0, 0]), np.array([160, 41, -118]), 20, 23),
        'weld2': (np.array([0, 0, 0]), np.array([160, 41, -108]), 20, 23),
        }


    # шаблоны для поиска
    # (x,y,z), (c,b,a), S, T
    @property
    def search_template_left_start(self):
        h = self.detail_params['h']
        d_s1 = self.detail_params['d_s1']
        l_r1 = self.detail_params['d_w'][self.current_edge]['l_r1']
        d_t1 = self.detail_params['d_t1']
        logging.info(f"!!!{l_r1}, {d_t1}")
        return {
        'via': (np.array([-d_s1, -60, h+150]), np.array([-180, 50, 120]), 20, 31),
        's1':(np.array([-d_s1, -60, 60]), np.array([-180, 50, 120]), 20, 31),
        't1':(np.array([-d_s1, -60, 0]), np.array([-180, 40, 120]), 20, 31),
        's2':(np.array([-d_s1, -60, h/2]), np.array([169, 40, 120]), 20, 31),
        't2':(np.array([-d_s1, 0, h/2]), np.array([169, 40, 120]), 20, 31),
        's3v1':(np.array([60 + l_r1 + d_t1, -60, 50]), np.array([-169, 40, 120]), 20, 31),
        's3v2':(np.array([60 + l_r1 + d_t1, 10, 50]), np.array([-169, 40, 120]), 20, 31),
        't3':(np.array([l_r1 + d_t1, 10, 50]), np.array([-169, 40, 120]), 20, 31),
        'departure':(np.array([60 + l_r1 + d_t1, -60, h+100]), np.array([-169, 50, 150]), 20, 31),
        }
    
    @property
    def search_template_left_end(self):
        h = self.detail_params['h']
        d_s2 = self.detail_params['d_s2']
        l_r2 = self.detail_params['d_w'][self.current_edge]['l_r2']
        d_t2 = self.detail_params['d_t2']
        return {
        #'via': (np.array([d_s2, -60, h+150]), np.array([-180, 50, 45]), 20, 31),
        'via': (np.array([-100 - l_r2, -60, h+150]), np.array([-180, 50, 45]), 20, 31),
        's1':(np.array([d_s2, -60, 60]), np.array([-180, 50, 45]), 20, 31),
        't1':(np.array([d_s2, -60, 0]), np.array([-180, 40, 45]), 20, 31),
        's2':(np.array([d_s2, -60, h/2]), np.array([169, 40, 60]), 20, 31),
        't2':(np.array([d_s2, 0, h/2]), np.array([169, 40, 60]), 20, 31),
        's3v1':(np.array([-60 - l_r2 - d_t2, -60, 50]), np.array([-169, 40, 30]), 20, 31),
        's3v2':(np.array([-60 - l_r2 - d_t2, 10, 50]), np.array([-169, 40, 30]), 20, 31),
        't3':(np.array([-l_r2 - d_t2, 10, 50]), np.array([-169, 40, 30]), 20, 31),
        'departure':(np.array([-100 - l_r2 - d_t2, -60, h+100]), np.array([-169, 50, 30]), 20, 31),
        }

    @property
    def search_template_right_start(self):
        h = self.detail_params['h']
        d_s1 = self.detail_params['d_s1']
        l_r1 = self.detail_params['d_w'][self.current_edge]['l_r1']
        d_t1 = self.detail_params['d_t1']
        logging.info(f"!!!{l_r1}, {d_t1}")
        return {
        'via': (np.array([-d_s1, 60, h+150]), np.array([-180, 50, -120]), 20, 23),
        's1':(np.array([-d_s1, 60, 60]), np.array([-180, 50, -120]), 20, 23),
        't1':(np.array([-d_s1, 60, 0]), np.array([-180, 40, -120]), 20, 23),
        's2':(np.array([-d_s1, 60, h/2]), np.array([169, 40, -120]), 20, 23),
        't2':(np.array([-d_s1, 0, h/2]), np.array([169, 40, -120]), 20, 23),
        's3v1':(np.array([60 + l_r1 + d_t1, 60, 50]), np.array([-169, 40, -120]), 20, 23),
        's3v2':(np.array([60 + l_r1 + d_t1, -10, 50]), np.array([-169, 40, -120]), 20, 23),
        't3':(np.array([l_r1 + d_t1, -10, 50]), np.array([-169, 40, -120]), 20, 23),
        'departure':(np.array([60 + l_r1 + d_t1, 60, h+100]), np.array([-169, 50, -150]), 20, 23),
        }

    @property
    def search_template_right_end(self):
        h = self.detail_params['h']
        d_s2 = self.detail_params['d_s2']
        l_r2 = self.detail_params['d_w'][self.current_edge]['l_r2']
        d_t2 = self.detail_params['d_t2']
        return {
        #'via': (np.array([d_s2, 60, h+150]), np.array([-180, 50, -45]), 20, 31),
        'via': (np.array([-100 - l_r2, 60, h+150]), np.array([-180, 50, -45]), 20, 23),
        's1':(np.array([d_s2, 60, 60]), np.array([-180, 50, -45]), 20, 23),
        't1':(np.array([d_s2, 60, 0]), np.array([-180, 40, -45]), 20, 23),
        's2':(np.array([d_s2, 60, h/2]), np.array([169, 40, -60]), 20, 23),
        't2':(np.array([d_s2, 0, h/2]), np.array([169, 40, -60]), 20, 23),
        's3v1':(np.array([-60 - l_r2 - d_t2, 60, 50]), np.array([-169, 40, -45]), 20, 23),
        's3v2':(np.array([-60 - l_r2 - d_t2, -10, 50]), np.array([-169, 40, -45]), 20, 23),
        't3':(np.array([-l_r2 - d_t2, -10, 50]), np.array([-169, 40, -45]), 20, 23),
        'departure':(np.array([-100 - l_r2 - d_t2, 60, h+100]), np.array([-169, 40, -45]), 20, 23),
    }
