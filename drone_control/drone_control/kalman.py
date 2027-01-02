class Kalman:
    def __init__(self, angle, accel=5.0, noise=2.0):
        self.x = angle
        self.v = 0.0
        self.pxx, self.pxv, self.pvv = noise**2, 0.0, 100.0
        self.q = accel**2
        self.r = noise**2

    def predict(self, dt):
        self.x += self.v * dt
        self.pxx += dt * (2 * self.pxv + dt * self.pvv) + self.q * dt**4 / 4
        self.pxv += dt * self.pvv + self.q * dt**3 / 2
        self.pvv += self.q * dt**2

    def update(self, measured):
        surprise = measured - self.x
        total = self.pxx + self.r
        kx, kv = self.pxx / total, self.pxv / total
        self.x += kx * surprise
        self.v += kv * surprise
        self.pvv -= kv * self.pxv
        self.pxv -= kx * self.pxv
        self.pxx -= kx * self.pxx


if __name__ == '__main__':
    kf = Kalman(0.0)
    for i in range(1, 13):
        true = i * 2.0
        kf.predict(0.25)
        if i not in (9, 10, 11):
            kf.update(true)
        print(f'true {true:4.1f}  guess {kf.x:4.1f}  speed {kf.v:3.1f}')