import pytest

def rt_yaml():
    return ["zhou", "ham", "ver"]

@pytest.fixture(scope="function",autouse= False,params=rt_yaml())
def setup_class(request):
    print("每个类前执行一次")
    yield request.param
    print("每个类后执行一次")