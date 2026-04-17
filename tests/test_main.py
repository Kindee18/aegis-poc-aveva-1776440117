import unittest
from src.main import AvevaDataHub, AWSClient, deploy_application
from unittest.mock import patch


class TestAvevaDataHub(unittest.TestCase):

    def test_check_health(self):
        data_hub = AvevaDataHub()
        health = data_hub.check_health()
        self.assertIn(health, ['healthy', 'unhealthy'])

    def test_scale(self):
        data_hub = AvevaDataHub()
        capacity = data_hub.scale(250)
        self.assertEqual(capacity, 250)


class TestAWSClient(unittest.TestCase):
    @patch('src.main.print')
    def test_create_instance(self, mock_print):
        aws_client = AWSClient()
        instance_id = aws_client.create_instance('t2.micro', 'ami-test')
        self.assertEqual(instance_id, 'i-mockinstance123')
        mock_print.assert_called()

    def test_get_instance_status(self):
        aws_client = AWSClient()
        status = aws_client.get_instance_status('i-mock-123')
        self.assertIn(status, ['running', 'stopped'])


class TestDeployApplication(unittest.TestCase):
    @patch('src.main.print')
    def test_deploy_application(self, mock_print):
        deploy_application("test-app", "./test_dockerfile")
        mock_print.assert_called()


if __name__ == '__main__':
    unittest.main()