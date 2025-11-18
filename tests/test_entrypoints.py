def test_hyp3_riverwidth(script_runner):
    ret = script_runner.run(['python', '-m', 'hyp3_riverwidth', '-h'])
    assert ret.success
