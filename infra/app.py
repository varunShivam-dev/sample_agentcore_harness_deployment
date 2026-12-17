from pathlib import Path

import aws_cdk as cdk

from aws_cdk import aws_lambda as lambda_


app = cdk.App()

stack = cdk.Stack(
    app,
    "CustomerServiceLambdaStack"
)

ROOT = Path(__file__).resolve().parent.parent


LAMBDA_FUNCTIONS = [
    {
        "id": "LookupCustomer",
        "name": "poc-lookup-customer",
        "folder": "lookup_customer"
    },
    {
        "id": "GetOrderHistory",
        "name": "poc-get-order-history",
        "folder": "get_order_history"
    },
    {
        "id": "ProcessRefund",
        "name": "poc-process-refund",
        "folder": "process_refund"
    }
]


for config in LAMBDA_FUNCTIONS:

    function = lambda_.Function(
        stack,
        config["id"],

        function_name=config["name"],

        runtime=lambda_.Runtime.PYTHON_3_12,

        handler="handler.lambda_handler",

        code=lambda_.Code.from_asset(
            str(
                ROOT
                / "lambdas"
                / config["folder"]
            )
        ),

        memory_size=128,

        timeout=cdk.Duration.seconds(30)
    )

    cdk.CfnOutput(
        stack,
        f"{config['id']}Arn",
        value=function.function_arn
    )


app.synth()