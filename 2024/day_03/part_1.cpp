#include <iostream>
#include <vector>
#include <optional>
using namespace std;

optional<int> parsemul(string::iterator i, string::iterator l)
{
	if (!string_view(i, l).starts_with("mul("))
		return nullopt;
	i += 4;
	if (i == l)
		return nullopt;
	int a = 0;
	while (*i >= '0' && *i <= '9')
	{
		a *= 10;
		a += *i - '0';
		i++;
		if (i == l)
			return nullopt;
	}
	if (*i != ',')
		return nullopt;
	i++;
	if (i == l)
		return nullopt;
	int b = 0;
	while (*i >= '0' && *i <= '9')
	{
		b *= 10;
		b += *i - '0';
		i++;
		if (i == l)
			return nullopt;
	}
	if (*i != ')')
		return nullopt;
	return a * b;
}

int main()
{
	string s((istreambuf_iterator<char>(cin)), istreambuf_iterator<char>());
	int r = 0;
	for (int i = 0; i < s.size(); i++)
	{
		optional v = parsemul(s.begin() + i, s.end());
		r += v.value_or(0);
	}
	cout << r << endl;

	return 0;
}
