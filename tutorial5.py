from abc import ABC, abstractmethod

class TradingStrategy(ABC):
    @abstractmethod
    def decide(self, price):
        ...
class BuyLowStrategy(TradingStrategy):
    def __init__(self, threshold):
        self.threshold = threshold
    def decide(self, price):
        return "BUY" if price < self.threshold else "Ask Ro'zimurod not official trader"
class SellHighStrategy(TradingStrategy):
    def __init__(self, threshold):
        self.threshold = threshold
    def decide(self, price):
        return "SELL" if price > self.threshold else "HOLD"
    
class AlwaysHoldStrategy(TradingStrategy):
    def decide(self, price):
        return "HOLD"
    

class Observer(ABC):
    @abstractmethod
    def update(self, price): ...

class Trader(Observer):
    def __init__(self, name, trading_strategy):
        self.name = name
        self.tr_strategy_obj = trading_strategy
    def update(self, price):
        print(f"{self.name}: {self.tr_strategy_obj.decide(price)} at ${price}")
    
class PriceLogger(Observer):
    def __init__(self):
        self.logs = 0
    def update(self, price):
        self.logs += 1
        print(f"📒 Logger: recorded ${price} (total: {self.logs})")
        
class Stock:
    def __init__(self, symbol):
        self.symbol = symbol
        self.observers = []
    def subscribe(self, observer: Observer):
        self.observers.append(observer)
    def unsubscribe(self, observer: Observer):
        self.observers.remove(observer)
    def set_price(self, price):
        print(f"📊 {self.symbol}: ${price}")
        for obs in self.observers:
            obs.update(price)

apple = Stock("AAPL")

apple.subscribe(Trader("Alisher", BuyLowStrategy(100)))
apple.subscribe(Trader("Sevara",  SellHighStrategy(150)))
apple.subscribe(Trader("Aziz",    AlwaysHoldStrategy()))
apple.subscribe(PriceLogger())

for price in [120, 90, 160, 140]:
    apple.set_price(price)
