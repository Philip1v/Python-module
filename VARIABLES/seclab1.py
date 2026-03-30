#1
deployment_targets = ["us-east-1","eu-west-1","ap-southeast-1"]
#2
# print(deployment_targets)
#3
# print(deployment_targets[0])
#4
# print(deployment_targets[1])
#5
deployment_targets.append("us-west-2")
#6
# print(deployment_targets)
#7
deployment_targets.append("eu-east-2")
#8
deployment_targets[1] = "eu-central-1"
#9
# print(deployment_targets)
#10
# print(deployment_targets[-1])
#11
# print(deployment_targets[-2])
#12
deployment_targets[0] = "us-central-1"
#13
# print(len(deployment_targets))
#14
# print(deployment_targets)
#15
deployment_targets.append("us-east-2")
deployment_targets[-2] = "israel-central-1"
print(deployment_targets)