output "lambda_function_name" {
  description = "Deployed Lambda Function Name"
  value       = aws_lambda_function.slack_notifier.function_name
}
