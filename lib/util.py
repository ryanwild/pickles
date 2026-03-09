def parse_verbose_info(user_prompt, response):
    info = f"User prompt: {user_prompt}\n"
    if response.usage_metadata.prompt_token_count is not None:
        info += f"Prompt tokens: {response.usage_metadata.prompt_token_count}\n"
    if response.usage_metadata.thoughts_token_count is not None:
        info += f"Response tokens: {response.usage_metadata.thoughts_token_count}\n"
    return info


def log_exit(message, exit_code):
    print(message)
    exit(exit_code)
