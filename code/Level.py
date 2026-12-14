#!/usr/bin/python
# -*- coding: utf-8 -*-

from abc import ABC, abstractmethod


class Level(ABC):

    def __init__(self):
        self.window: Surface = None
        self.name: str = None
        self.entity_list: list = None

    @abstractmethod
    def run(self):
        pass
