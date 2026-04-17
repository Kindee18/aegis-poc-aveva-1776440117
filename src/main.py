import random

class AvevaDataHub:
    def __init__(self):
        self.health = 'healthy'
        self.capacity = 100
        self.name = "MockAvevaDataHub"

    def check_health(self):
        """Simulates a health check for the AVEVA Data Hub."""
        if random.random() < 0.1:  # Simulate occasional failure
            self.health = 'unhealthy'
        else:
            self.health = 'healthy'
        return self.health

    def scale(self, new_capacity):
        """Simulates scaling the AVEVA Data Hub capacity."""
        print(f"Scaling {self.name} to {new_capacity}")
        self.capacity = new_capacity
        return self.capacity


class AWSClient:
    def __init__(self):
        pass

    def create_instance(self, instance_type, ami):
        """Mocks creating an AWS EC2 instance."""
        print(f"Mocking EC2 instance creation: type={instance_type}, AMI={ami}")
        return 'i-mockinstance123'

    def get_instance_status(self, instance_id):
        """Mocks getting the status of an AWS EC2 instance."""
        if random.random() < 0.2:
            return 'stopped'
        else:
            return 'running'


def deploy_application(app_name, dockerfile_path):
    """Mocks deploying a containerized application to Kubernetes."""
    print(f"Mock deploying {app_name} from {dockerfile_path} to a Kubernetes cluster.")


if __name__ == '__main__':
    data_hub = AvevaDataHub()
    print(f"{data_hub.name} - Health: {data_hub.check_health()}")
    print(f"{data_hub.name} - Scaling: {data_hub.scale(200)}")

    aws_client = AWSClient()
    instance_id = aws_client.create_instance('t2.micro', 'ami-12345')
    print(f"Instance ID: {instance_id}")
    print(f"Instance Status: {aws_client.get_instance_status(instance_id)}")

    deploy_application("my-aveva-app", "./Dockerfile")