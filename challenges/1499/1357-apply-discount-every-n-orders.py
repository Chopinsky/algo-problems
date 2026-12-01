'''
1357-apply-discount-every-n-orders
'''


class Cashier:
  def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
    self.d = (100.0 - discount) / 100.0
    self.p = {pid:price for pid, price in zip(products, prices)}
    self.n = n
    self.cnt = 1

  def getBill(self, product: list[int], amount: list[int]) -> float:
    cost = sum(amnt * self.p.get(i, 0) for i, amnt in zip(product, amount))
    if self.cnt % self.n == 0:
      cost *= self.d

    self.cnt += 1
    self.cnt %= self.n

    return cost


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
