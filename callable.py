'''
Imagine you're developing a Food Delivery Application
The applicatio can run in three environments:
Development
Testing
Production
'''

#Define Configuration classes
class DevConfig:
    database = "sqlite.db"
    debug = True
class TestConfig:
    database = "test.db"
    debug = True
class ProdConfig:
    database = "mysql://food_app"
    debug = False

#Step2: Define callable
def get_config(environment):
    if environment == "dev":
        return DevConfig()
    elif environment == "test":
        return TestConfig()
    else:
        return ProdConfig()
    
#STep3: Use the factory
env = "dev"

config = get_config(env)

print(config.database)
print(config.debug)