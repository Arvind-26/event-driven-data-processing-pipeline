output "s3_bucket_name" {
  value = aws_s3_bucket.data_bucket.bucket
}

output "processor_lambda" {
  value = aws_lambda_function.processor.function_name
}

output "report_lambda" {
  value = aws_lambda_function.reporter.function_name
}
