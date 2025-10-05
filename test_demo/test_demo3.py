import logging
import pytest




class Test_Demo():

    # def setup_method(self):
    #     print("每个用例前执行一次")

    @pytest.mark.slow
    def test_example_functionality(self):
        print("啥也没有")
        assert 1 == 1

    @pytest.mark.slow
    def test_logs(self):
        logging.basicConfig(
            level=logging.DEBUG,
            format='%(asctime)s - %(levelname)s - %(message)s'
        )

        # 2. 再打印
        logging.debug("勇士")
        logging.info("湖人")
        logging.warning("太阳")
        logging.error("雄鹿")
        logging.critical("热火")

    @pytest.mark.slow
    def test_example_functionality2(self,setup_class):
        print("2啥也没有" + setup_class)
        assert 1 == 1
